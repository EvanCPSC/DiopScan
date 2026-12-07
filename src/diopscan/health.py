from flask import jsonify

from . import app
from .predict import MODEL_PATHS


@app.route("/health", methods=["GET"])
def health():
    # Report whether the API's required model files are available.
    models_available = all(path.is_file() for path in MODEL_PATHS.values())
    return jsonify(
        {
            "status": "ready" if models_available else "models_missing",
            "models_available": models_available,
        }
    )
