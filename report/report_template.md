# Sentiment Analysis Model Comparison: BERT vs DistilBERT

**Student name(s):** [ADD NAMES]  
**Course / section:** [ADD COURSE]  
**Instructor:** [ADD NAME]  
**Date:** [ADD DATE]

## Abstract
This project compares BERT and DistilBERT for binary English sentiment classification using the SST-2 validation dataset. BERT uses bidirectional Transformer representations, while DistilBERT applies knowledge distillation to produce a smaller model. Both public fine-tuned checkpoints are evaluated on identical validation examples using accuracy, precision, recall, F1-score, inference latency, and model size. A Gradio application exposes both predictions through an API, and a Three.js frontend visualizes live results. **Insert measured results after running the evaluation script; no experimental values should be estimated or fabricated.**

## 1. Introduction
Sentiment analysis is a natural language processing task that identifies the polarity expressed in text. It is commonly used to analyze product reviews, movie reviews, and customer feedback. Transformer-based language models can use context from both sides of a token to represent sentence meaning. This project studies the trade-off between a standard BERT model and its compressed DistilBERT alternative.

### Objectives
1. Review two published approaches to Transformer language modelling.
2. Compare their architecture and computational characteristics.
3. Evaluate two SST-2 fine-tuned checkpoints on the same validation split.
4. Measure predictive performance, latency, and model size.
5. deploy both models behind a Hugging Face Gradio API and connect a Three.js frontend.

## 2. Research Paper Summaries

### 2.1 BERT
Devlin et al. (2019) introduced Bidirectional Encoder Representations from Transformers (BERT). The model is pretrained using bidirectional context, allowing each token representation to use information from both left and right context. The pretrained model can then be fine-tuned for downstream tasks by adding a task-specific output layer. The original paper reports results across multiple NLP benchmarks, including GLUE.

**Strengths:** contextual bidirectional representations; adaptable to several NLP tasks; strong benchmark performance.  
**Limitations:** relatively large model and computational requirements compared with compressed alternatives.

### 2.2 DistilBERT
Sanh et al. (2019) introduced DistilBERT, a smaller Transformer trained using knowledge distillation during pretraining. Its training objective combines language-modelling, distillation, and cosine-distance losses. The authors report a model that is 40% smaller while retaining 97% of language understanding capabilities and running 60% faster in their reported comparison.

**Strengths:** lower parameter count; reduced storage and inference cost; retains much of BERT's performance.  
**Limitations:** compression can involve a performance trade-off; results depend on task, hardware, and implementation.

## 3. Method and Dataset
The experiment uses the GLUE benchmark's SST-2 validation split. SST-2 contains English sentences labelled as positive or negative sentiment. Both checkpoints receive the same sentence strings and are evaluated against the same labels.

**BERT checkpoint:** `yoshitomo-matsubara/bert-base-uncased-sst2`  
**DistilBERT checkpoint:** `distilbert/distilbert-base-uncased-finetuned-sst-2-english`

The project reuses public fine-tuned checkpoints. It does not reproduce BERT or DistilBERT pretraining from scratch. Each model uses its own tokenizer, with truncation at 128 tokens. Predictions are obtained using the highest softmax probability.

## 4. Experimental Setup
- Dataset split: GLUE SST-2 validation.
- Device: [FILL AFTER RUN]
- Operating system: [FILL AFTER RUN]
- Python version: [FILL AFTER RUN]
- Transformers version: [FILL AFTER RUN]
- Batch size: [FILL AFTER RUN]
- Maximum sequence length: 128.
- Metrics: accuracy, binary precision, binary recall, binary F1.
- Runtime: warm-up pass followed by timed inference batches.
- Model size: parameter count and downloaded checkpoint directory size.

Both models must run on the same machine and use the same evaluation examples. Inference latency is reported as average milliseconds per sample under the stated batch size and hardware conditions.

## 5. Results

Replace the placeholders using `evaluation/results.json`.

| Metric | BERT | DistilBERT |
|---|---:|---:|
| Accuracy | [FILL AFTER RUN] | [FILL AFTER RUN] |
| Precision | [FILL AFTER RUN] | [FILL AFTER RUN] |
| Recall | [FILL AFTER RUN] | [FILL AFTER RUN] |
| F1-score | [FILL AFTER RUN] | [FILL AFTER RUN] |
| Mean inference time (ms/sample) | [FILL AFTER RUN] | [FILL AFTER RUN] |
| Parameters | [FILL AFTER RUN] | [FILL AFTER RUN] |
| Checkpoint size (MB) | [FILL AFTER RUN] | [FILL AFTER RUN] |

### Comparison with published findings
The BERT paper reports results on GLUE, while the DistilBERT paper reports performance and efficiency comparisons for its distilled model. These original paper results should not be treated as identical to this project's checkpoint evaluation unless the task, split, metric, and setup match. Discuss differences in checkpoint training, dataset split, hardware, software versions, and evaluation protocol.

## 6. Deployment and Frontend
Both checkpoints are loaded by a Gradio application. Its `/predict` endpoint accepts a sentence and returns each model's predicted label, confidence, and inference time. The Three.js frontend sends user input to the Space API and displays the returned values. Its 3D scene represents the two model architectures with separate animated objects and supports camera rotation and zoom.

**Hugging Face Space URL:** [ADD AFTER DEPLOYMENT]  
**Frontend live URL:** [ADD AFTER DEPLOYMENT]  
**Source repository:** [ADD AFTER UPLOAD]

## 7. Discussion
Use the measured results to discuss the balance between predictive quality and computational efficiency. If one model has higher accuracy, quantify the difference in percentage points. If DistilBERT has lower latency or a smaller checkpoint, quantify that difference using the measured values. Avoid claiming that one model is universally better: the conclusion should be limited to this dataset, these checkpoints, and the tested hardware.

## 8. Limitations
The evaluation uses English movie-review-style sentiment data and binary labels. Real-world text may contain sarcasm, mixed sentiment, slang, domain-specific language, or languages not represented in SST-2. Confidence scores are model outputs and should not be interpreted as calibrated probabilities without a separate calibration study. Timing can vary by hardware, load, and batch size.

## 9. Conclusion
This project provides a controlled comparison of BERT and DistilBERT on SST-2 and demonstrates how pretrained NLP models can be deployed through an API and connected to an interactive web frontend. Complete this section after evaluation by stating which model performed better on each measured criterion and explaining the observed trade-off.

## References
Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. *Proceedings of NAACL-HLT 2019*, 4171–4186. https://doi.org/10.18653/v1/N19-1423

Sanh, V., Debut, L., Chaumond, J., & Wolf, T. (2019). DistilBERT, a distilled version of BERT: Smaller, faster, cheaper and lighter. *arXiv:1910.01108*. https://arxiv.org/abs/1910.01108

Hugging Face. (n.d.). *GLUE benchmark dataset: SST-2*. https://huggingface.co/datasets/nyu-mll/glue

Hugging Face. (n.d.). *BERT fine-tuned on SST-2* [Model checkpoint]. https://huggingface.co/yoshitomo-matsubara/bert-base-uncased-sst2

Hugging Face. (n.d.). *DistilBERT base uncased fine-tuned on SST-2* [Model checkpoint]. https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english

Gradio. (n.d.). *Gradio documentation*. https://www.gradio.app/docs

Three.js. (n.d.). *Three.js documentation*. https://threejs.org/docs/
