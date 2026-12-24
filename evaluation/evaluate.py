import argparse
import json
import os
import time
from pathlib import Path

import torch
from datasets import load_dataset
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_IDS = {
    "BERT": "yoshitomo-matsubara/bert-base-uncased-sst2",
    "DistilBERT": "distilbert/distilbert-base-uncased-finetuned-sst-2-english",
}
def model_disk_size(model_id):
    try:
        from huggingface_hub import snapshot_download

        folder = Path(snapshot_download(model_id))

        safetensors_file = folder / "model.safetensors"
        pytorch_file = folder / "pytorch_model.bin"

        if safetensors_file.exists():
            size = safetensors_file.stat().st_size
        elif pytorch_file.exists():
            size = pytorch_file.stat().st_size
        else:
            return None

        return round(size / (1024 ** 2), 2)

    except Exception:
        return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max_samples", type=int, default=0,
                        help="0 means use the full validation set.")
    parser.add_argument("--output", default="results.json")
    parser.add_argument("--batch_size", type=int, default=16)
    args = parser.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dataset = load_dataset("nyu-mll/glue", "sst2", split="validation")
    if args.max_samples > 0:
        dataset = dataset.select(range(min(args.max_samples, len(dataset))))

    texts = dataset["sentence"]
    labels = dataset["label"]
    report = {
        "dataset": "GLUE SST-2 validation",
        "samples": len(dataset),
        "device": str(device),
        "models": {},
    }

    for name, model_id in MODEL_IDS.items():
        print(f"Loading {name}: {model_id}")
        tokenizer = AutoTokenizer.from_pretrained(model_id, use_fast=False)
        model = AutoModelForSequenceClassification.from_pretrained(model_id).to(device)
        model.eval()
        predictions, latencies = [], []

        # Warm-up to reduce one-time initialization effects.
        warm_inputs = tokenizer(texts[:min(8, len(texts))], return_tensors="pt",
                                padding=True, truncation=True, max_length=128)
        warm_inputs = {k: v.to(device) for k, v in warm_inputs.items()}
        with torch.inference_mode():
            _ = model(**warm_inputs)

        for start_idx in range(0, len(texts), args.batch_size):
            batch_texts = texts[start_idx:start_idx + args.batch_size]
            encoded = tokenizer(batch_texts, return_tensors="pt", padding=True,
                                truncation=True, max_length=128)
            encoded = {k: v.to(device) for k, v in encoded.items()}
            if device.type == "cuda":
                torch.cuda.synchronize()
            t0 = time.perf_counter()
            with torch.inference_mode():
                logits = model(**encoded).logits
            if device.type == "cuda":
                torch.cuda.synchronize()
            elapsed = time.perf_counter() - t0
            latencies.append(elapsed / len(batch_texts) * 1000)
            predictions.extend(torch.argmax(logits, dim=-1).cpu().tolist())

        precision, recall, f1, _ = precision_recall_fscore_support(
            labels, predictions, average="binary", zero_division=0
        )
        param_count = sum(p.numel() for p in model.parameters())
        report["models"][name] = {
            "model_id": model_id,
            "accuracy": round(accuracy_score(labels, predictions), 4),
            "precision": round(float(precision), 4),
            "recall": round(float(recall), 4),
            "f1": round(float(f1), 4),
            "mean_inference_ms_per_sample": round(sum(latencies) / len(latencies), 3),
            "parameter_count": param_count,
            "checkpoint_size_mb": model_disk_size(model_id),
        }
        del model, tokenizer
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    Path(args.output).write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    print(f"Saved results to {args.output}")

if __name__ == "__main__":
    main()
