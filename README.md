# Prayogshala PS-3
Use JupyterLab Terminal in the attached persistent data volume. No API key required.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export LLM_MODEL=qwen2.5:7b
export OLLAMA_HOST=http://127.0.0.1:11434
export OLLAMA_TIMEOUT=1200
python collect.py
python -u run.py --limit 5 --out demo
python -u run.py --limit 100 --out outputs
```
Start an approved Ollama installation with `ollama serve` in another terminal, and pull the selected model with `ollama pull qwen2.5:7b`. For limited VRAM use qwen2.5:3b instead. Internet required for installation, model and collection. If collection is blocked, upload genuine data/reviews.csv from Colab. If interrupted, rerun the identical command with the same model, dataset and code; checkpoint resumes validated reviews. Do not delete checkpoint or change dataset mid-run. Use a new output folder if changing model or code.

Inspect report.md, results.json, five_examples.json, challenge.json, prompt.txt, llm_responses.jsonl, CSVs and both PNGs in outputs. Manually review five examples and challenge, document actual errors and mixed opinions. Ratings are not ground truth. Include student portal screenshot (no password), source, dataset, README, actual outputs and evaluation. No results are pre-generated.
