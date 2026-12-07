DIOPSCAN — LOCAL SETUP AND RUNNING INSTRUCTIONS

+=====+ Project purpose +=====+

DiopScan is a coursework image-classification application. Its Flask API
accepts a skin-lesion image and returns predictions from two ResNet18 models.
The Svelte frontend is a separate development application. The API result is
an AI estimate, not a medical diagnosis; do not use it for clinical decisions.

+=====+ System requirements +=====+

- Operating system: Linux, macOS, or Windows. Docker Desktop is recommended
  for the most consistent API setup; Docker Engine is also supported.
- API runtime: Python 3.14 (the project requires Python >=3.14), or Docker.
- Frontend runtime: Node.js 22 LTS and npm (npm is included with Node.js).
- Frameworks/libraries: Flask, PyTorch, TorchVision, Pillow; SvelteKit,
  Svelte, TypeScript, and Vite for the frontend.
- Internet access is needed to install dependencies.
- The two trained model files are included in models/:
  resnet18_finetuned.pt and resnet18_sqrt_weights.pt.

+=====+ Install the API with Docker (recommended) +=====+

1. Install Docker Desktop (Windows/macOS) or Docker Engine (Linux), and make
   sure Docker is running.
2. Open a terminal in the project root (the folder containing this file and
   the Dockerfile).
3. Build the API image:

   docker build -t diopscan-api .

   The build downloads the CPU-only PyTorch dependencies and copies the model
   files into the image. It may take several minutes and use several gigabytes
   of disk space.

+=====+ Run the API with Docker +=====+

Start the API from the project root:

   docker run --rm -p 7860:7860 diopscan-api

Leave this terminal running. The API is available at http://localhost:7860.
The container loads both models when its worker starts, so initial startup can
be slower. No environment variables are required for the default setup.

In another terminal, check API health:

   curl http://localhost:7860/health

Send a JPG or PNG image for a prediction (replace the example path):

   curl -X POST http://localhost:7860/predict -F "image=@/path/to/image.jpg"

On Windows PowerShell, use curl.exe instead of curl if curl is aliased:

   curl.exe -X POST http://localhost:7860/predict -F "image=@C:\path\to\image.jpg"

Uploads are limited to 10 MiB. The endpoint returns JSON. Do not upload
patient-identifiable images unless you have approval and appropriate privacy
protections.

+=====+ Alternative: run the API directly with Python +=====+

1. Install uv (https://docs.astral.sh/uv/getting-started/installation/).
2. From the project root, install the locked project dependencies:

   uv sync

3. Start the Flask API:

   uv run flask --app diopscan run --host 127.0.0.1 --port 7860

4. Check it at http://127.0.0.1:7860/health and send requests to
   http://127.0.0.1:7860/predict as described above (use port 7860).

The model paths can be changed with DIOPSCAN_FINETUNED_MODEL and
DIOPSCAN_SQRT_MODEL. The uncertainty cutoff can be changed with
DIOPSCAN_UNCERTAINTY_THRESHOLD (default 0.5). Defaults expect the model files
inside models/ relative to the project root.

+=====+ Install and run the frontend +=====+

The frontend is separate from the API. Its Vite development server proxies
`/api` requests to the API at `http://127.0.0.1:7860`. Start the API first,
then install and start the frontend:

1. Install Node.js 22 LTS.
2. In a terminal, change to the site directory:

   cd site

3. Install dependencies from the lockfile:

   npm ci

4. Start the development server:

   npm run dev

Open the local URL printed by Vite (normally http://localhost:5173). Keep the
terminal running. The scan page sends one JPG or PNG image to the API and
shows the returned prediction. Scan summaries are stored in this browser's local
storage; uploaded image data is not saved by the frontend. To create a
production build instead, run `npm run build` from site/.

+=====+ Project contents +=====+
- src/diopscan/: Flask API and prediction code
- models/: trained model weights required by the API
- site/: SvelteKit frontend
- notebooks/: training/preprocessing notebooks
- Dockerfile: reproducible CPU-based API container
