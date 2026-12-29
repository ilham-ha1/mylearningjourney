# mylearningjourney

My study notes and practice notebooks, from Python basics to deep learning, as preparation for research.
Completed courses are backed by Coursera certificates; the dates below come from each certificate's verification page.

**Progress:** 13 of 16 roadmap courses completed (5/5 core courses + research support + 7 optional) · last updated 29 December 2026

## Course mind map

Arrows show the suggested learning path, not official Coursera prerequisites.

```mermaid
flowchart TD
    classDef main fill:#27223d,stroke:#b7a7ff,stroke-width:2px,color:#edf0f7
    classDef optional fill:#16332e,stroke:#85dbb8,stroke-width:1px,stroke-dasharray:5 4,color:#edf0f7
    classDef done fill:#16332e,stroke:#85dbb8,stroke-width:2px,color:#edf0f7
    classDef research fill:#352c20,stroke:#f0ce98,stroke-width:2px,color:#edf0f7

    subgraph F["FOUNDATIONS"]
        direction LR
        PY["<b>CORE</b><br/>Python for Data Science & AI<br/><i>Python · NumPy · pandas</i><br/>✅ 2 Dec 2026"]:::main
        ML["<b>CORE</b><br/>Machine Learning with Python<br/><i>Baseline · metrics · evaluation</i><br/>✅ 5 Dec 2026"]:::main
        NN["<b>CORE</b><br/>Introduction to Neural Networks<br/>and PyTorch<br/><i>Tensor · autograd · training loop</i><br/>✅ 10 Dec 2026"]:::main
        DL["<b>CORE</b><br/>Deep Learning with PyTorch<br/><i>MLP · RNN/LSTM · optimization</i><br/>✅ 12 Dec 2026"]:::main
        PY --> ML --> NN --> DL
    end
    style F fill:#171f2d,stroke:#2a3445,color:#a4afc2
    linkStyle 0,1,2 stroke:#b7a7ff,stroke-width:2px

    GNN["<b>OPTIONAL</b><br/>Hands-On Graph Neural<br/>Networks Using Python<br/><i>GCN · GAT · GraphSAGE</i><br/>✅ 19 Dec 2026"]:::done
    GEN["<b>OPTIONAL</b><br/>Programming Generative AI:<br/>Image and Language Models<br/><i>Autoencoder · VAE · diffusion</i><br/>✅ 20 Dec 2026"]:::done
    GPU["<b>OPTIONAL</b><br/>Deep Learning: Advanced Backbones<br/>and Efficient GPU Training<br/><i>ViT · AMP · DDP/FSDP · tracking</i><br/>✅ 16 Dec 2026"]:::done
    NLP["<b>CORE</b><br/>Gen AI Foundational Models for<br/>NLP & Language Understanding<br/><i>Embeddings · encoder–decoder · Seq2Seq</i><br/>✅ 12 Dec 2026"]:::main
    DATA["<b>OPTIONAL</b><br/>Data Prep for Machine Learning<br/>in Python<br/><i>Pandas · EDA · encoding · scaling</i><br/>✅ 27 Dec 2026"]:::done
    SL1["<b>OPTIONAL</b><br/>Statistical Learning for<br/>Engineering Part 1<br/><i>MLE · regression · SVM</i><br/>⬜ not started"]:::optional
    SL2["<b>OPTIONAL</b><br/>Statistical Learning for<br/>Engineering Part 2<br/><i>GDA · Naive Bayes · GMM/EM</i><br/>⬜ not started"]:::optional

    F -->|Graph data| GNN
    F -->|Generative models| GEN
    F -->|Vision & GPU| GPU
    F -->|Sequence data| NLP
    F -->|Data preparation| DATA
    F -->|Statistical learning| SL1 --> SL2

    VIS["<b>OPTIONAL</b><br/>Introduction to Deep Learning<br/><i>Transformer/ViT · CLIP · contrastive learning · coding lab</i><br/>✅ 21 Dec 2026"]:::done
    LORA["<b>OPTIONAL</b><br/>Fine-Tune Your Own LLM:<br/>LoRA, QLoRA & PEFT<br/><i>Adapting pretrained models</i><br/>✅ 22 Dec 2026"]:::done
    MFOUND["<b>OPTIONAL</b><br/>Multimodal AI Foundations,<br/>Embeddings and Retrieval<br/><i>Architecture · CLIP · semantic search</i><br/>✅ 28 Dec 2026"]:::done

    NLP --> VIS --> LORA
    VIS -->|Multimodal concepts| MFOUND

    REP["<b>SUPPORTS ALL RESEARCH PATHS</b><br/>Reproduce and Evaluate AI Research Workflows<br/><i>Ablation · controlled experiments · reproducibility</i><br/>✅ 13 Dec 2026"]:::research
    F -.-> REP
```

**Legend:** purple = core course · green = optional course · yellow = supports all research paths ·
✅ completed (certificate date) · ⬜ not started (dashed border)

## Certificate timeline

| Date | Course | Summary | Grade | Folder | Practice | Certificate |
| --- | --- | --- | --- | --- | --- | --- |
| 2&nbsp;Dec 2026 | [Python for Data Science & AI: Hands-On Development](https://www.coursera.org/learn/python-for-applied-data-science-ai) | Python basics, NumPy, pandas, files, JSON/APIs, and a sensor-data cleaning pipeline ([visual](00-python/01%20-%20summary_illustration.png)) | 100% | [00](00-python) | — | [verify](https://www.coursera.org/account/accomplishments/verify/CF1TDIJ3IJZR) |
| 5&nbsp;Dec 2026 | [Machine Learning with Python](https://www.coursera.org/learn/machine-learning-with-python) | ML workflow, regression, classification, evaluation metrics, tuning, and a churn case ([infographic](summary/06%20-%20Machine%20Learning%20with%20Python%20Course%20Overview.png)) | 88.57% | [01](01-introduction%20to%20ML), [practice](01-introduction%20to%20ML%20practice) | [notebook 06](code/06-machine-learning-python.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/QE2B4UQZIL9R) |
| 10&nbsp;Dec 2026 | [Introduction to Neural Networks and PyTorch](https://www.coursera.org/learn/deep-neural-networks-with-pytorch) | Network layers and activations, PyTorch training loop, backpropagation, evaluation, and regularization ([infographic](summary/03%20-%20Neural%20Networks%20and%20PyTorch%20Course%20Guide.png)) | 98% | [02](02-introduction%20to%20DeepLearning), [test](02-introduction%20to%20DeepLearning%20Test) | [notebook 03](code/03-neural-networks-pytorch.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/E7OQQEVLPWGF) |
| 12&nbsp;Dec 2026 | [Deep Learning with PyTorch](https://www.coursera.org/learn/deep-learning-with-pytorch) | Tensors and autograd, MLPs, CNNs, RNN, LSTM, GRU, transfer learning, regularization, and optimization ([infographic](summary/04%20-%20PyTorch%20Deep%20Learning%20Course%20Roadmap.png)) | 96.62% | [03](03-Deep%20Learning%20w%20Pytorch) | [notebook 04](code/04-deep-learning-pytorch.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/ZV1OZB7MMN2B) |
| 12&nbsp;Dec 2026 | [Gen AI Foundational Models for NLP & Language Understanding](https://www.coursera.org/learn/gen-ai-foundational-models-for-nlp-and-language-understanding) | Text representations, n-grams, Word2Vec, RNN/Seq2Seq, BLEU and perplexity, responsible NLP ([infographic](summary/10%20-%20NLP%20Foundational%20Models%20Course%20Infographic.png)) | 91.66% | [04](04-NLP%20and%20Language%20Understanding) | [notebook 10](code/10-nlp-foundations.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/66PFA3BD3CGZ) |
| 13&nbsp;Dec 2026 | [Reproduce and Evaluate AI Research Workflows](https://www.coursera.org/learn/reproduce-and-evaluate-ai-research-workflows) | Controlled ablations, fair comparisons, seeds and configuration tracking, result interpretation, reproducibility ([infographic](summary/12%20-%20Ablation%20Studies_%20Reproducible%20ML%20Experiments.png)) | 90% | [05](05-Reproduce%20and%20Evaluate%20AI%20Research%20Workflows) | [notebook 12](code/12-ablation-reproducibility.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/PIFG71FAV3MM) |
| 16&nbsp;Dec 2026 | [Deep Learning: Advanced Backbones and Efficient GPU Training](https://www.coursera.org/learn/deep-learning-advanced-backbones-and-efficient-gpu-training) | ResNet, ConvNeXt, ViT, normalization/RoPE, mixed precision, gradient accumulation, DDP/FSDP, profiling ([infographic](summary/07%20-%20Deep%20Learning%20Backbone%20Training%20Roadmap.png)) | 96.25% | [06](06-Deep%20Learning%3A%20Advanced%20Backbones%20and%20Efficient%20GPU) | [notebook 07](code/07-advanced-backbones-gpu.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/GL3N6KBHUBY8) |
| 19&nbsp;Dec 2026 | [Hands-On Graph Neural Networks Using Python](https://www.coursera.org/learn/packt-hands-on-graph-neural-networks-using-python-) | Graph learning and embeddings, GCN, GAT, GraphSAGE, GIN, node and link prediction, temporal graphs, explainability ([infographic](summary/08%20-%20Hands-On%20Graph%20Neural%20Networks%20Infographic.png)) | 95.56% | [07](07-Graph%20NN/Hands-On-Graph-Neural-Networks-Using-Python) | [notebook 08](code/08-graph-neural-networks.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/CNVDYWI24ILQ) |
| 20&nbsp;Dec 2026 | [Programming Generative AI: Image and Language Models](https://www.coursera.org/learn/pearson-programming-generative-ai-video-course-2-zmq5p) | Image CNNs, autoencoders and VAEs, diffusion, transformer-based text modeling, image generation and language inference ([infographic](summary/09%20-%20Generative%20AI%20Programming%20Infographic.png)) | 93.33% | [08](08-GEN%20AI%20Image%20and%20Language) | [notebook 09](code/09-generative-ai.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/YKWATGZ3NN62) |
| 21&nbsp;Dec 2026 | [Introduction to Deep Learning](https://www.coursera.org/learn/introduction-to-deep-learning-boulder) | Neural-network foundations, CNNs, RNN/LSTMs, attention, Transformers, ViT, CLIP, diffusion ([infographic](summary/05%20-%20Deep%20Learning%20Course%20Infographic%20Roadmap.png)) | 90.95% | [09](09-Intro%20Deep%20Learning%20wClip) | [notebook 05](code/05-intro-deep-learning.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/YVERAZUURCQ9) |
| 22&nbsp;Dec 2026 | [Fine-Tune Your Own LLM: LoRA, QLoRA & PEFT](https://www.coursera.org/learn/fine-tune-your-own-llm-lora-qlora--peft) | SFT, LoRA/QLoRA, instruction and preference data, DPO/ORPO, adapter evaluation and serving ([infographic](summary/11%20-%20Fine-Tune%20Your%20Own%20LLM%20Infographic.png)) | 88% | [10](10-FineTune%20LoRA%2C%20QLoRA%20%26%20PEFT) | [notebook 11](code/11-finetune-llm-lora.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/YNZJHL2Y0CRJ) |
| 27&nbsp;Dec 2026 | [Data Prep for Machine Learning in Python](https://www.coursera.org/learn/data-prep-for-machine-learning-python) | Data validation and cleaning, EDA, imputation, train-test split, feature engineering, encoding/scaling, feature selection, leakage prevention ([infographic](summary/01%20-%20Data%20Prep%20for%20Machine%20Learning%20in%20Python.png)) | 85% | [12](12-Data%20Preparation%20ML) | [notebook 01](code/01-data-prep.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/ONVP8THDV70K) |
| 28&nbsp;Dec 2026 | [Multimodal AI Foundations, Embeddings and Retrieval](https://www.coursera.org/learn/multimodal-ai-foundations-embeddings-retrieval) | Multimodal architectures, preprocessing, CLIP, embeddings, and semantic retrieval ([infographic](summary/13%20-%20Multimodal%20AI%20Embeddings%20%26%20Retrieval%20Infographic.png)) | 85% | [13](13-Multimodal%20AI%20Foundations,%20Embeddings%20and%20Retrieval) | [notebook 13](code/13-multimodal-embeddings-retrieval.ipynb) | [verify](https://www.coursera.org/account/accomplishments/verify/1FW2DHG72AFH) |

**Practice** notebooks are complete PyTorch walkthroughs of each infographic with saved results, followed by a challenge that applies the same ideas to a different case.
There is also one for Probability and Statistics, which has no certificate row yet: [02-probability-statistics](code/02-probability-statistics.ipynb) ([infographic](summary/02%20-Probability%20and%20Statistics%20Course%20Infographic.png)).

### Not started yet (optional)

- [Statistical Learning for Engineering Part 1](https://www.coursera.org/learn/statistical-learning-for-engineering-part-1) — Northeastern University; maximum likelihood estimation, gradient descent, bias-variance, linear and logistic regression, Ridge/Lasso, and SVM with kernels, using Python and PyTorch (about 36 hours).
- [Statistical Learning for Engineering Part 2](https://www.coursera.org/learn/statistical-learning-for-engineering-part-2) — Northeastern University; Gaussian Discriminant Analysis, Naive Bayes, decision trees, neural networks, Gaussian Mixture Models with EM, and dimensionality reduction, using Python and PyTorch (about 25 hours).
