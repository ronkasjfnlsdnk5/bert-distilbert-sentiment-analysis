import time
import torch
import gradio as gr
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_IDS = {
    "BERT": "yoshitomo-matsubara/bert-base-uncased-sst2",
    "DistilBERT": "distilbert/distilbert-base-uncased-finetuned-sst-2-english",
}
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def load_model(model_id):
    tokenizer = AutoTokenizer.from_pretrained(model_id, use_fast=False)
    model = AutoModelForSequenceClassification.from_pretrained(model_id)
    model.to(DEVICE)
    model.eval()
    return tokenizer, model

MODELS = {name: load_model(model_id) for name, model_id in MODEL_IDS.items()}

def classify(text, tokenizer, model):
    inputs = tokenizer(
        text, return_tensors="pt", truncation=True, max_length=128
    )
    inputs = {key: value.to(DEVICE) for key, value in inputs.items()}
    with torch.inference_mode():
        logits = model(**inputs).logits
        probabilities = torch.softmax(logits, dim=-1)[0]
    predicted_id = int(torch.argmax(probabilities).item())
    labels = model.config.id2label
    label = labels.get(predicted_id, str(predicted_id)).upper()
    # Standardize common checkpoint labels for display.
    if label in {"LABEL_1", "1"}:
        label = "POSITIVE"
    elif label in {"LABEL_0", "0"}:
        label = "NEGATIVE"
    return {
        "label": label,
        "confidence": round(float(probabilities[predicted_id].item()), 4),
        "probabilities": {
            str(labels.get(i, i)).upper(): round(float(probabilities[i].item()), 4)
            for i in range(len(probabilities))
        },
    }

def predict(text):
    if not text or not text.strip():
        raise gr.Error("Please enter a sentence.")
    results = {}
    for name, (tokenizer, model) in MODELS.items():
        start = time.perf_counter()
        result = classify(text.strip(), tokenizer, model)
        result["latency_ms"] = round((time.perf_counter() - start) * 1000, 2)
        results[name] = result
    return results

with gr.Blocks(title="BERT vs DistilBERT Sentiment Lab") as demo:
    gr.Markdown("# BERT vs DistilBERT: Sentiment Analysis")
    gr.Markdown("Enter an English sentence. Both models process the same input.")
    sentence = gr.Textbox(
        label="Input sentence",
        placeholder="The movie was surprisingly enjoyable.",
        lines=3
    )
    run_button = gr.Button("Compare models", variant="primary")
    output = gr.JSON(label="Live model results")
    run_button.click(fn=predict, inputs=sentence, outputs=output, api_name="predict")

if __name__ == "__main__":
    demo.launch()
