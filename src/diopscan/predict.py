import os
from functools import lru_cache
from pathlib import Path

import torch
from flask import jsonify, request
from PIL import Image, UnidentifiedImageError
from torchvision import models, transforms

from . import app

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MiB upload limit
MAX_IMAGE_PIXELS = 25_000_000

# HAM10000 class codes mapped to labels that make sense to website users.
CLASS_LABELS = {
    "akiec": "Actinic keratoses",
    "bcc": "Basal cell carcinoma",
    "bkl": "Benign keratosis-like lesions",
    "df": "Dermatofibroma",
    "mel": "Melanoma",
    "nv": "Melanocytic nevi",
    "vasc": "Vascular lesions",
}
CLASS_CODES = list(CLASS_LABELS)
MODEL_PATHS = {
    "finetuned": Path(
        os.environ.get("DIOPSCAN_FINETUNED_MODEL", "models/resnet18_finetuned.pt")
    ),
    "sqrt_weights": Path(
        os.environ.get("DIOPSCAN_SQRT_MODEL", "models/resnet18_sqrt_weights.pt")
    ),
}
UNCERTAINTY_THRESHOLD = float(os.environ.get("DIOPSCAN_UNCERTAINTY_THRESHOLD", "0.5"))
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# Match the image size and normalization used when training the ResNet models.
PREPROCESS = transforms.Compose(
    [
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ]
)


@lru_cache(maxsize=1)
def load_models():
    # Load both trained models once, then reuse them for future requests.
    missing = [str(path) for path in MODEL_PATHS.values() if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Model weights not found: {', '.join(missing)}")

    loaded = {}
    for name, path in MODEL_PATHS.items():
        model = models.resnet18(weights=None)
        model.fc = torch.nn.Linear(model.fc.in_features, len(CLASS_CODES))
        model.load_state_dict(torch.load(path, map_location=DEVICE, weights_only=True))
        loaded[name] = model.to(DEVICE).eval()
    return loaded


@app.errorhandler(413)
def request_too_large(_error):
    return jsonify({"error": "Image upload must be 10 MiB or smaller."}), 413


@app.route("/predict", methods=["POST"])
def predict():
    # Classify an uploaded image and report when the models are unsure.
    if "image" not in request.files:
        return jsonify({"error": "Please attach an image in the 'image' field."}), 400
    try:
        with Image.open(request.files["image"].stream) as image:
            if image.width * image.height > MAX_IMAGE_PIXELS:
                return jsonify({"error": "Image dimensions are too large."}), 400
            tensor = PREPROCESS(image.convert("RGB")).unsqueeze(0).to(DEVICE)
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        return (
            jsonify(
                {"error": "We couldn't read that file as an image. Try a JPG or PNG."}
            ),
            400,
        )

    try:
        models_by_name = load_models()
    except FileNotFoundError as error:
        return jsonify({"error": str(error)}), 503

    with torch.inference_mode():
        outputs = {
            name: torch.softmax(model(tensor)[0], dim=0).cpu()
            for name, model in models_by_name.items()
        }
    # Average both models' probabilities so neither model decides on its own.
    average_scores = torch.stack(list(outputs.values())).mean(dim=0)
    ranked_scores = sorted(
        zip(CLASS_CODES, average_scores.tolist()),
        key=lambda item: item[1],
        reverse=True,
    )
    top_code, confidence = ranked_scores[0]

    # Simple rule-based uncertainty check: disagreement or a weak top score.
    model_predictions = {
        name: CLASS_LABELS[CLASS_CODES[int(scores.argmax())]]
        for name, scores in outputs.items()
    }
    models_agree = len(set(model_predictions.values())) == 1
    uncertainty_reasons = []
    if not models_agree:
        uncertainty_reasons.append("The two models predicted different classes.")
    if confidence < UNCERTAINTY_THRESHOLD:
        uncertainty_reasons.append("The models were not confident enough.")

    return jsonify(
        {
            "prediction": CLASS_LABELS[top_code],
            "class_code": top_code,
            "confidence": confidence,
            "probabilities": {
                CLASS_LABELS[code]: probability for code, probability in ranked_scores
            },
            "model_predictions": model_predictions,
            "uncertain": bool(uncertainty_reasons),
            "uncertainty_reasons": uncertainty_reasons,
            "message": (
                "This result is uncertain. Please consult a qualified medical professional."
                if uncertainty_reasons
                else "This is an AI estimate, not a medical diagnosis."
            ),
        }
    )
