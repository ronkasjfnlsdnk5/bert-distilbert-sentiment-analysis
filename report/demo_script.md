# 2–3 minute demo script

**0:00–0:20 — Introduction**  
"Our project compares two Transformer approaches for sentiment analysis: BERT and DistilBERT. Both classify the same English sentence as positive or negative."

**0:20–0:50 — Research and dataset**  
"BERT uses bidirectional contextual representations. DistilBERT uses knowledge distillation to create a smaller model. We evaluate public fine-tuned checkpoints on the SST-2 validation dataset."

**0:50–1:40 — Live website**  
"Here is our Three.js frontend. I will enter a sentence and submit it. The frontend sends the text to our Hugging Face Space API. The API calls both models and returns their predictions and confidence scores. The 3D objects represent the two models and can be rotated and zoomed."

**1:40–2:20 — Results**  
"Our evaluation measures accuracy, precision, recall, F1, inference time, and model size. These are our measured results from the same validation split and hardware."  
[Show your completed results table.]

**2:20–2:40 — Conclusion**  
"The comparison shows the trade-off between predictive performance and efficiency for these checkpoints. The result is limited to the SST-2 dataset and our evaluation setup."
