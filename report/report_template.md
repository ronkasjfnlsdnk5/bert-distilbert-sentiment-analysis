# \# Sentiment Analysis Model Comparison: BERT vs DistilBERT

# 

# Student 1:\*\* Roniq Raj — 24108270  

# Student 2:\*\* Bilal Yar — 24108252  

# Course:\*\* BS Artificial Intelligence  

# Semester:\*\* 5  

# Section:\*\* D  

# Instructor:\*\* \[Instructor Name]  

# Report Date:\*\* 24 December 2026

# 

# \## Abstract

# 

# This project presents a comparative evaluation of BERT and DistilBERT for binary English sentiment classification using the GLUE SST-2 validation dataset. Both models use publicly available fine-tuned checkpoints and are evaluated on the same 872 validation samples under identical experimental conditions. Performance is measured using accuracy, precision, recall, and F1-score, while computational efficiency is assessed through mean inference time, parameter count, and checkpoint size.

# 

# BERT achieved an accuracy of 92.55% and an F1-score of 92.66%, while DistilBERT achieved an accuracy of 91.06% and an F1-score of 91.37%. DistilBERT demonstrated lower mean inference time at 39.147 ms per sample compared with BERT's 79.407 ms per sample. It also required fewer parameters and less storage. The results demonstrate a trade-off between predictive performance and computational efficiency. A Gradio backend and Three.js frontend were developed to demonstrate the models through an interactive application.

# 

# \## 1. Introduction

# 

# Sentiment analysis is a Natural Language Processing (NLP) task that identifies the emotional polarity expressed in text, commonly classified as positive or negative. It is widely used in product reviews, movie reviews, customer feedback, and opinion analysis.

# 

# Transformer-based language models have significantly improved NLP by capturing contextual relationships between words. BERT uses bidirectional Transformer representations, whereas DistilBERT uses knowledge distillation to create a smaller and more computationally efficient model.

# 

# \### Objectives

# 

# \- Review the BERT and DistilBERT approaches.

# \- Compare their architecture and computational characteristics.

# \- Evaluate both models using the same SST-2 validation samples.

# \- Measure predictive performance, inference latency, and model size.

# \- Deploy both models through a Gradio backend and connect them to a Three.js frontend.

# 

# \## 2. Research Paper Summaries

# 

# \### 2.1 BERT

# 

# Devlin et al. (2019) introduced Bidirectional Encoder Representations from Transformers (BERT). BERT uses bidirectional contextual representations, allowing each token to consider information from both left and right contexts.

# 

# The model is pretrained using masked language modelling and next sentence prediction objectives in its original formulation. It can subsequently be fine-tuned for different NLP tasks, including sentiment classification.

# 

# \*\*Strengths:\*\*

# \- Bidirectional contextual understanding.

# \- Adaptability to multiple NLP tasks.

# \- Strong performance on several language understanding benchmarks.

# 

# \*\*Limitations:\*\*

# \- Relatively high parameter count.

# \- Greater storage and computational requirements compared with smaller distilled models.

# 

# \### 2.2 DistilBERT

# 

# Sanh et al. (2019) introduced DistilBERT, a smaller Transformer model trained through knowledge distillation. Its training combines language modelling, distillation, and cosine-distance objectives.

# 

# The authors reported that DistilBERT is approximately 40% smaller than BERT while retaining 97% of its language understanding capabilities and running approximately 60% faster in their reported comparison.

# 

# \*\*Strengths:\*\*

# \- Lower parameter count.

# \- Reduced storage requirements.

# \- Improved computational efficiency.

# \- Retains much of BERT's language understanding performance.

# 

# \*\*Limitations:\*\*

# \- Compression may involve a performance trade-off.

# \- Actual performance depends on the dataset, checkpoint, hardware, and implementation.

# 

# \## 3. Method and Dataset

# 

# The experiment uses the validation split of the GLUE benchmark's Stanford Sentiment Treebank (SST-2) dataset. SST-2 contains English sentences labelled with positive or negative sentiment.

# 

# Both models are evaluated using the same 872 validation samples and their corresponding ground-truth labels.

# 

# \*\*Model checkpoints:\*\*

# 

# \- BERT: `yoshitomo-matsubara/bert-base-uncased-sst2`

# \- DistilBERT: `distilbert/distilbert-base-uncased-finetuned-sst-2-english`

# 

# The project uses publicly available fine-tuned checkpoints rather than training either model from scratch. Each model uses its corresponding tokenizer. Input sequences are truncated to a maximum length of 128 tokens.

# 

# Predicted sentiment is selected using the highest softmax probability.

# 

# \## 4. Experimental Setup

# 

# The evaluation was conducted under the following conditions:

# 

# | Configuration | Value |

# |---|---|

# | Dataset | GLUE SST-2 |

# | Dataset split | Validation |

# | Total samples | 872 |

# | Device | CPU |

# | Operating system | Microsoft Windows 11 Pro |

# | Python | 3.13.9 |

# | PyTorch | 2.16.0+cpu |

# | Transformers | 5.27.1 |

# | Batch size | 16 |

# | Maximum sequence length | 128 |

# | Warm-up | Up to 8 samples |

# | Inference mode | `torch.inference\_mode()` |

# 

# Accuracy, precision, recall, and F1-score were used to evaluate predictive performance.

# 

# Inference efficiency was measured using mean milliseconds per sample. A warm-up stage was performed before timed evaluation batches. CUDA synchronization was included when a GPU was available; however, the recorded evaluation was performed on CPU.

# 

# Model complexity was assessed using parameter count and downloaded checkpoint directory size.

# 

# Both models were evaluated on the same machine and validation examples to maintain a consistent comparison.

# 

# \## 5. Results

# 

# The following table presents the actual evaluation results obtained from `evaluation/results.json`.

# 

# | Metric | BERT | DistilBERT |

# |---|---:|---:|

# | Accuracy | 0.9255 (92.55%) | 0.9106 (91.06%) |

# | Precision | 0.9297 | 0.8978 |

# | Recall | 0.9234 | 0.9302 |

# | F1-score | 0.9266 (92.66%) | 0.9137 (91.37%) |

# | Mean inference time (ms/sample) | 79.407 | 39.147 |

# | Parameters | 109,483,778 | 66,955,010 |

# | Checkpoint size (MB) | 417.67 | 255.43 |

# 

# \### 5.1 Comparison with Published Findings

# 

# The original BERT research introduced bidirectional Transformer pretraining and demonstrated its effectiveness across several NLP benchmarks, including GLUE.

# 

# The DistilBERT research demonstrated that knowledge distillation can reduce model size and computational requirements while retaining much of the original model's language understanding performance.

# 

# The results of this project are consistent with the general efficiency motivation behind DistilBERT. However, the published research results are not directly interchangeable with this experiment because the checkpoints, datasets, evaluation conditions, hardware, and software environments may differ.

# 

# The current experiment provides a comparison of two specific publicly available fine-tuned checkpoints on the SST-2 validation split.

# 

# \## 6. Deployment and Frontend

# 

# The project includes a Gradio-based backend that loads both sentiment analysis checkpoints and provides predictions through an API.

# 

# The prediction interface accepts an English sentence and returns the predicted sentiment label, confidence score, and inference time for both models.

# 

# A Three.js frontend was developed using Vite and JavaScript. It connects to the backend API and displays the model predictions through an interactive interface.

# 

# The frontend includes a 3D visualization representing the two models, with camera rotation and zoom functionality.

# 

# \*\*Deployment information:\*\*

# 

# \- Hugging Face Space: \[Verify and insert deployed URL]

# \- Frontend live URL: \[Verify and insert deployed URL]

# \- GitHub repository: https://github.com/ronkasjfnlsdnk5/bert-distilbert-sentiment-analysis

# 

# The live deployment URLs should only be added after confirming that the services are accessible.

# 

# \## 7. Discussion

# 

# The experimental results show that BERT achieved higher accuracy, precision, and F1-score than DistilBERT on the selected SST-2 validation dataset.

# 

# BERT achieved 92.55% accuracy, compared with 91.06% for DistilBERT, representing a difference of 1.49 percentage points. Its F1-score was also higher by 1.29 percentage points.

# 

# However, DistilBERT demonstrated better computational efficiency. Its mean inference time was 39.147 ms per sample, compared with 79.407 ms for BERT. This represents approximately 50.7% lower mean inference time.

# 

# DistilBERT also used fewer parameters. It contained 66,955,010 parameters, compared with 109,483,778 for BERT. Its checkpoint size was 255.43 MB, while BERT's checkpoint size was 417.67 MB.

# 

# These findings demonstrate that BERT achieved better predictive performance in this experiment, whereas DistilBERT offered lower inference latency and storage requirements.

# 

# The results are specific to the selected checkpoints, SST-2 validation samples, and CPU evaluation environment. They should not be interpreted as proof that one architecture is universally superior.

# 

# \## 8. Limitations

# 

# This experiment has several limitations:

# 

# \- The evaluation uses English movie-review-style sentiment data.

# \- The classification task is limited to binary positive and negative labels.

# \- The results are based on specific publicly available fine-tuned checkpoints.

# \- The evaluation was conducted on CPU, and performance may differ on GPU hardware.

# \- Real-world text may contain sarcasm, mixed sentiment, slang, and domain-specific language.

# \- Confidence scores are model outputs and have not been independently calibrated.

# \- Inference latency may vary depending on hardware, system load, and batch size.

# 

# \## 9. Conclusion

# 

# This project successfully compared BERT and DistilBERT for binary sentiment classification using 872 samples from the GLUE SST-2 validation dataset.

# 

# BERT achieved higher accuracy (92.55%) and F1-score (92.66%), demonstrating stronger predictive performance in the conducted experiment. DistilBERT achieved lower mean inference time (39.147 ms per sample), a smaller checkpoint size (255.43 MB), and a lower parameter count (66,955,010).

# 

# The results demonstrate a practical trade-off between predictive performance and computational efficiency. BERT may be preferable when higher predictive performance is the primary requirement, while DistilBERT may be suitable when reduced latency, storage, and computational requirements are important.

# 

# The project also demonstrates the integration of Transformer-based sentiment classification models with a Gradio API and an interactive Three.js frontend.

# 

# \## 10. References

# 

# Devlin, J., Chang, M.-W., Lee, K., \& Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. \*Proceedings of NAACL-HLT 2019\*, 4171–4186. https://doi.org/10.18653/v1/N19-1423

# 

# Sanh, V., Debut, L., Chaumond, J., \& Wolf, T. (2019). DistilBERT, a distilled version of BERT: Smaller, faster, cheaper and lighter. \*arXiv preprint arXiv:1910.01108\*. https://arxiv.org/abs/1910.01108

# 

# Hugging Face. (n.d.). \*GLUE benchmark dataset: SST-2\*. https://huggingface.co/datasets/nyu-mll/glue

# 

# Hugging Face. (n.d.). \*BERT fine-tuned on SST-2\* \[Model checkpoint]. https://huggingface.co/yoshitomo-matsubara/bert-base-uncased-sst2

# 

# Hugging Face. (n.d.). \*DistilBERT base uncased fine-tuned on SST-2\* \[Model checkpoint]. https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english

# 

# Gradio. (n.d.). \*Gradio documentation\*. https://www.gradio.app/docs

# 

# Three.js. (n.d.). \*Three.js documentation\*. https://threejs.org/docs/

