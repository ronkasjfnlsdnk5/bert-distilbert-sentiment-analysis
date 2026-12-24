# Sentiment Model Comparison: BERT vs DistilBERT

A research-based comparison of two Transformer approaches for binary sentiment classification on SST-2, with a Gradio API on Hugging Face Spaces and a Three.js frontend.

## Models
- BERT checkpoint: `yoshitomo-matsubara/bert-base-uncased-sst2`
- DistilBERT checkpoint: `distilbert/distilbert-base-uncased-finetuned-sst-2-english`
- Dataset: `glue`, configuration `sst2`

These are public fine-tuned checkpoints. This project evaluates the checkpoints; it does **not** reproduce the original papers' pretraining.

## Project structure
- `space/app.py`: loads both models and exposes a Gradio `/predict` API.
- `space/requirements.txt`: Space dependencies.
- `evaluation/evaluate.py`: evaluates both checkpoints on the same SST-2 validation split and records metrics, model parameter counts, file sizes, and inference latency.
- `frontend/`: Vite + Three.js interface that calls the public Gradio Space.
- `report/report_template.md`: report draft and result placeholders.
- `report/presentation_outline.md`: 10-minute presentation outline.
- `report/demo_script.md`: 2–3 minute demo script.

## 1. Run evaluation
Python 3.10+ recommended.

```bash
cd evaluation
pip install -r requirements.txt
python evaluate.py --max_samples 0 --output results.json
```
`--max_samples 0` evaluates the full validation split. Use a smaller number only for a quick test, and clearly state that in the report. The first run downloads models and dataset.

## 2. Run the Hugging Face Space locally
```bash
cd space
pip install -r requirements.txt
python app.py
```
The app accepts a sentence and returns both model predictions and confidence scores. The `/predict` function is exposed as a Gradio API endpoint. The frontend calls it with the Gradio JavaScript client's positional input array (`[text]`).

## 3. Deploy the Space
1. Create a new **Gradio** Space on https://huggingface.co/new-space.
2. Upload `space/app.py` and `space/requirements.txt` to the Space repository root.
3. Wait for the build to finish and test the interface.
4. Open the Space's **Use via API** section and verify the endpoint name is `/predict`.
5. Copy the Space ID (for example, `username/space-name`).

Do not put an access token in source code. Public Spaces can be called without a token if their settings permit it. Keep private credentials in Space Secrets only when genuinely needed.

## 4. Run the Three.js frontend
```bash
cd frontend
npm install
```
Create `frontend/.env` from `.env.example` and set:
```env
VITE_SPACE_ID=your-huggingface-username/your-space-name
```
Then:
```bash
npm run dev
```
For production, deploy the frontend to a static hosting service and set the same environment variable in its build settings.

## 5. Fair evaluation rules
- Same SST-2 validation examples for both models.
- Same text input and label mapping.
- No model-specific preprocessing beyond each model's own tokenizer.
- Report accuracy, precision, recall, F1, average inference latency, and parameter count.
- Run on the same hardware/runtime. Record CPU/GPU and software versions.
- Run at least one warm-up pass before measuring latency.
- Do not compare results from different machines as if they were controlled.

## 6. Before submission
- Get instructor approval for both papers and model choices.
- Run evaluation and replace every `[FILL AFTER RUN]` placeholder in the report.
- Deploy the Space and frontend, then add the actual URLs.
- Test API calls from the deployed frontend.
- Record your own demo video and presentation.
