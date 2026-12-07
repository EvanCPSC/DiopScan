FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app/src

# Install CPU-only PyTorch; CUDA wheels add several GB and the API uses CPU inference.
RUN uv pip install --system flask pillow gunicorn numpy filelock typing-extensions sympy networkx jinja2 fsspec setuptools requests \
    && uv pip install --system --no-deps \
        --index-url https://download.pytorch.org/whl/cpu \
        'torch>=2.14,<2.15' 'torchvision>=0.29,<0.30'

COPY src ./src
COPY models ./models
COPY gunicorn.conf.py .

EXPOSE 7860
CMD ["sh", "-c", "gunicorn --config gunicorn.conf.py --bind 0.0.0.0:${PORT:-7860} --workers 1 --threads 2 --timeout 120 'diopscan:app'"]
