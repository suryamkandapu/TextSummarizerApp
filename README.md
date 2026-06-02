# TextSummarizerApp

A minimal local Text Summarizer web app using a HuggingFace Transformer model.
This repository contains a simple frontend (`index.html`) and a backend FastAPI app (`app.py`) that can load a locally saved model in `saved_summary_model/` to generate summaries.

## Features
- Lightweight frontend with an inline CSS-styled page.
- FastAPI backend ready to serve summarization requests.
- Local model files stored under `saved_summary_model/` (safetensors/tokenizer files included).

## Prerequisites
- macOS / Linux / Windows with Python 3.10+ installed
- ~4+ GB free disk space for model files (varies by model)

## Recommended Python packages
A minimal set of packages your app will likely require:

- fastapi
- uvicorn
- transformers
- torch (or `torch`/`diffusers` backend appropriate for your model)
- safetensors
- accelerate (optional)

You can install these manually or use a `requirements.txt` approach.

## Install & Run (local)
1. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate     # Windows (PowerShell)
```

2. Install packages (example):

```bash
pip install fastapi uvicorn transformers safetensors torch accelerate
```

3. Start the backend server (from project root):

```bash
uvicorn app:app --reload
```

4. Open the frontend in your browser:
- Open `index.html` directly (for a static demo), or
- If the frontend makes API calls to the FastAPI backend, open `http://127.0.0.1:8000/` (or the route your app exposes).

## Model files
The project expects a local model under `saved_summary_model/` (this repo already includes the folder with tokenizer and model files). If you replace the model, ensure the directory contains the usual files such as:

- `config.json`
- `generation_config.json`
- `model.safetensors` (or `pytorch_model.bin`)
- `tokenizer.json`, `tokenizer_config.json`

Adjust `app.py` model-loading code if you change file names or use a different framework.

## Project structure

- `app.py` — FastAPI backend (serves summarization requests)
- `index.html` — Frontend page with inline CSS
- `saved_summary_model/` — Local model and tokenizer files

## Notes
- If you plan to deploy, check dependency versions and pin them in `requirements.txt`.
- GPU acceleration requires installing a PyTorch build that matches your CUDA drivers.

## Next steps I can do for you
- Create a `requirements.txt` with pinned versions
- Wire the frontend form to the backend API endpoints
- Add example curl commands and sample inputs

---

If you'd like I can also create `requirements.txt` now — tell me if you want pinned versions or the latest packages.