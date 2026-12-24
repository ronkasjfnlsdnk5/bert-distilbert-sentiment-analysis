
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

sentence = "The movie was amazing and I really enjoyed it."

models = {
    "BERT": "yoshitomo-matsubara/bert-base-uncased-sst2",
    "DistilBERT": "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
}

for name, model_id in models.items():
    print("\nLoading", name)

    tokenizer = AutoTokenizer.from_pretrained(model_id, use_fast=False)
    model = AutoModelForSequenceClassification.from_pretrained(model_id)
    model.eval()

    inputs = tokenizer(sentence, return_tensors="pt", truncation=True, max_length=128)

    with torch.inference_mode():
        logits = model(**inputs).logits

    probabilities = torch.softmax(logits, dim=-1)[0]
    prediction = int(torch.argmax(probabilities))

    print("Prediction:", model.config.id2label[prediction])
    print("Confidence:", round(float(probabilities[prediction]), 4))
    
    del model, tokenizer
