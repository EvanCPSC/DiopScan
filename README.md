# DiopScan

CPSC 481- A machine learning application designed to analyze medical images and
detect potential signs of cancer

# Notebooks

## Run notebooks

```
uv sync
uv run --with jupyter jupyter lab notebooks/preprocess.ipynb
```


# API

Place `resnet18_finetuned.pt` and `resnet18_sqrt_weights.pt` in the `models/` directory, then start the API:

```sh
uv sync
uv run flask --app diopscan run
```

Check that the models are available:

```sh
curl http://127.0.0.1:5000/health
```

Send an image for prediction:

```sh
curl -X POST http://127.0.0.1:5000/predict \
  -F "image=@/path/to/image.jpg"
```

## Run with Docker

```sh
docker build -t diopscan-api .
docker run --rm -p 7860:7860 diopscan-api
```

The API will be available at `http://localhost:7860`.

## Google Cloud Run

Build and deploy from the repository root (the model files must be present in `models/`):

```sh
gcloud run deploy diopscan-api \\
  --source . \\
  --region YOUR_REGION \\
  --memory 2Gi \\
  --cpu 2 \\
  --cpu-boost \\
  --min 1 \\
  --concurrency 1 \\
  --timeout 120
```

The service listens on Cloud Run's `PORT`, loads both models when its Gunicorn worker starts, and accepts uploads up to 10 MiB. `--min 1` and `--cpu-boost` reduce user-visible cold starts but incur ongoing cost; newly scaled instances still need startup time. Increase memory/CPU only after measuring real inference latency and memory use. Keep Cloud Run authentication enabled unless public access is intentional; for browser access, put an authenticated backend/proxy in front rather than embedding credentials in the frontend. Do not send patient-identifiable images unless your deployment meets applicable privacy and regulatory requirements. Predictions are not medical diagnoses.

# Frontend

To run commands on the frontend, please `cd` into the `site` directory:

```sh
cd site
```

## Developing

Once you've created a project and installed dependencies with `npm install` (or `pnpm install` or `yarn`), start a development server:

```sh
npm run dev

# or start the server and open the app in a new browser tab
npm run dev -- --open
```

## Building

To create a production version of your app:

```sh
npm run build
```