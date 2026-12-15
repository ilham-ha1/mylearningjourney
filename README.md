# jupyter-nt

My study notes and practice notebooks, from Python basics to deep learning, as preparation for research.
Every course is backed by a Coursera certificate; the dates below come from each certificate's verification page.

**Progress:** 6 of 12 roadmap courses completed (5/5 core courses + research support) · 1 Specialization (8 courses) completed · last updated 15 December 2026

## Course mind map

Arrows show the suggested learning path, not official Coursera prerequisites.

```mermaid
flowchart TD
    classDef main fill:#27223d,stroke:#b7a7ff,stroke-width:2px,color:#edf0f7
    classDef optional fill:#16332e,stroke:#85dbb8,stroke-width:1px,stroke-dasharray:5 4,color:#edf0f7
    classDef progress fill:#16332e,stroke:#85dbb8,stroke-width:2px,color:#edf0f7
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

    GNN["<b>OPTIONAL</b><br/>Hands-On Graph Neural<br/>Networks Using Python<br/><i>GCN · GAT · GraphSAGE</i><br/>⬜ not started"]:::optional
    GEN["<b>OPTIONAL</b><br/>Programming Generative AI:<br/>Image and Language Models<br/><i>Autoencoder · VAE · diffusion</i><br/>⬜ not started"]:::optional
    GPU["<b>OPTIONAL</b><br/>Deep Learning: Advanced Backbones<br/>and Efficient GPU Training<br/><i>ViT · AMP · DDP/FSDP · tracking</i><br/>🔄 in progress"]:::progress
    NLP["<b>CORE</b><br/>Gen AI Foundational Models for<br/>NLP & Language Understanding<br/><i>Embeddings · encoder–decoder · Seq2Seq</i><br/>✅ 12 Dec 2026"]:::main

    F -->|Graph data| GNN
    F -->|Generative models| GEN
    F -->|Vision & GPU| GPU
    F -->|Sequence data| NLP

    VIS["<b>OPTIONAL</b><br/>Modern AI Models for Vision<br/>and Multimodal Understanding<br/><i>Transformer/ViT · CLIP · alignment</i><br/>⬜ not started"]:::optional
    LORA["<b>OPTIONAL</b><br/>Fine-Tune Your Own LLM:<br/>LoRA, QLoRA & PEFT<br/><i>Adapting pretrained models</i><br/>⬜ not started"]:::optional
    MM["<b>OPTIONAL</b><br/>End-to-End Multimodal AI:<br/>Fine-Tuning, Fusion, and MLOps<br/><i>Fusion · retrieval · pipeline</i><br/>⬜ not started"]:::optional

    NLP --> VIS --> LORA
    VIS -->|Combining modalities| MM

    REP["<b>SUPPORTS ALL RESEARCH PATHS</b><br/>Reproduce and Evaluate AI Research Workflows<br/><i>Ablation · controlled experiments · reproducibility</i><br/>✅ 13 Dec 2026"]:::research
    F -.-> REP

    SPEC["<b>SPECIALIZATION</b><br/>Systematic ML Optimization<br/><i>8 courses · evaluation, debugging, optimization, fusion</i><br/>✅ 15 Dec 2026"]:::research
    REP -.-> SPEC
```

**Legend:** purple = core course · green = optional course · yellow = supports all research paths ·
✅ completed (certificate date) · 🔄 in progress · ⬜ not started (dashed border)

## Certificate timeline

| Completed | Course | Track | Grade | Folder | Certificate |
| --- | --- | --- | --- | --- | --- |
| 2 Dec 2026 | [Python for Data Science & AI: Hands-On Development](https://www.coursera.org/learn/python-for-applied-data-science-ai) | Core | 100% | [00-python](00-python) | [verify](https://www.coursera.org/account/accomplishments/verify/CF1TDIJ3IJZR) |
| 5 Dec 2026 | [Machine Learning with Python](https://www.coursera.org/learn/machine-learning-with-python) | Core | 88.57% | [01-introduction to ML](01-introduction%20to%20ML), [practice](01-introduction%20to%20ML%20practice) | [verify](https://www.coursera.org/account/accomplishments/verify/QE2B4UQZIL9R) |
| 10 Dec 2026 | [Introduction to Neural Networks and PyTorch](https://www.coursera.org/learn/deep-neural-networks-with-pytorch) | Core | 98% | [02-introduction to DeepLearning](02-introduction%20to%20DeepLearning), [test](02-introduction%20to%20DeepLearning%20Test) | [verify](https://www.coursera.org/account/accomplishments/verify/E7OQQEVLPWGF) |
| 12 Dec 2026 | [Deep Learning with PyTorch](https://www.coursera.org/learn/deep-learning-with-pytorch) | Core | 96.62% | [03-Deep Learning w Pytorch](03-Deep%20Learning%20w%20Pytorch) | [verify](https://www.coursera.org/account/accomplishments/verify/ZV1OZB7MMN2B) |
| 12 Dec 2026 | [Gen AI Foundational Models for NLP & Language Understanding](https://www.coursera.org/learn/gen-ai-foundational-models-for-nlp-and-language-understanding) | Core | 91.66% | [04-NLP and Language Understanding](04-NLP%20and%20Language%20Understanding) | [verify](https://www.coursera.org/account/accomplishments/verify/66PFA3BD3CGZ) |
| 13 Dec 2026 | [Reproduce and Evaluate AI Research Workflows](https://www.coursera.org/learn/reproduce-and-evaluate-ai-research-workflows) | Research support | 90% | [05-Reproduce and Evaluate AI Research Workflows](05-Reproduce%20and%20Evaluate%20AI%20Research%20Workflows) | [verify](https://www.coursera.org/account/accomplishments/verify/PIFG71FAV3MM) |
| 15 Dec 2026 | **Systematic ML Optimization Specialization** (8 courses below) | Specialization | – | `05-02` … `05-09` | [verify](https://www.coursera.org/account/accomplishments/specialization/6QITPKAJOQWA) |
| 13 Dec 2026 | ↳ Evaluate and Create ML Workflows Visually | Specialization | 100% | [05-02-Visual Evaluation](05-02-Visual%20Evaluation) | [verify](https://www.coursera.org/account/accomplishments/verify/TWQ4M3FJPKK2) |
| 13 Dec 2026 | ↳ Optimize Deep Learning: Stabilize and Diagnose Models | Specialization | 80% | [05-03-Stabilize and Diagnose Models](05-03-Stabilize%20and%20Diagnose%20Models) | [verify](https://www.coursera.org/account/accomplishments/verify/BQ9ZRS8Z5SME) |
| 13 Dec 2026 | ↳ Choose Cost-Effective ML Algorithms Fast | Specialization | 90% | [05-04-Choose Cost Effective ML Algorithms Fast](05-04-Choose%20Cost%20Effective%20ML%20Algorithms%20Fast) | [verify](https://www.coursera.org/account/accomplishments/verify/01VMZ81QXJST) |
| 13 Dec 2026 | ↳ Automate, Optimize, and Monitor ML Models | Specialization | 100% | [05-05-Automate, optimize, and monitor ML Models](05-05-Automate%2C%20optimize%2C%20and%20monitor%20ML%20Models) | [verify](https://www.coursera.org/account/accomplishments/verify/GBLS89AJMI2D) |
| 13 Dec 2026 | ↳ Debug Neural Networks: Analyze Training Dynamics | Specialization | 100% | [05-06-Debug Neural Networks Analyze Training Dynamics](05-06-Debug%20Neural%20Networks%20Analyze%20Training%20Dynamics) | [verify](https://www.coursera.org/account/accomplishments/verify/3XN45C3QTH52) |
| 14 Dec 2026 | ↳ Evaluate Vision Errors: Identify Failure Patterns | Specialization | 80% | [05-07-Systematic Error Analysis](05-07-Systematic%20Error%20Analysis) | [verify](https://www.coursera.org/account/accomplishments/verify/TXF8GDJPP8UJ) |
| 15 Dec 2026 | ↳ Analyze Multimodal AI for Business Insights | Specialization | 80% | [05-08-Analyze Multimodal AI for Business Insights](05-08-Analyze%20Multimodal%20AI%20for%20Business%20Insights) | [verify](https://www.coursera.org/account/accomplishments/verify/4L6I7TNWJCXS) |
| 15 Dec 2026 | ↳ Analyze and Optimize Fusion Algorithms | Specialization | 90% | [05-09-Analyze and Optimize Fusion Algorithms](05-09-Analyze%20and%20Optimize%20Fusion%20Algorithms) | [verify](https://www.coursera.org/account/accomplishments/verify/6KSL2ZPLZV5R) |
| 🔄 in progress | [Deep Learning: Advanced Backbones and Efficient GPU Training](https://www.coursera.org/learn/deep-learning-advanced-backbones-and-efficient-gpu-training) | Optional | – | [06-Deep Learning: Advanced Backbones and Efficient GPU](06-Deep%20Learning%3A%20Advanced%20Backbones%20and%20Efficient%20GPU) | – |

### Not started yet (optional)

- [Hands-On Graph Neural Networks Using Python](https://www.coursera.org/learn/packt-hands-on-graph-neural-networks-using-python-)
- [Programming Generative AI: Image and Language Models](https://www.coursera.org/learn/pearson-programming-generative-ai-video-course-2-zmq5p)
- [Modern AI Models for Vision and Multimodal Understanding](https://www.coursera.org/learn/modern-ai-models-vision-multimodal-understanding)
- [Fine-Tune Your Own LLM: LoRA, QLoRA & PEFT](https://www.coursera.org/learn/fine-tune-your-own-llm-lora-qlora--peft)
- [End-to-End Multimodal AI: Fine-Tuning, Fusion, and MLOps](https://www.coursera.org/learn/end-to-end-multimodal-ai-fine-tuning-fusion-and-mlops)

Pick branches that match the research direction; optional courses don't all need to be taken at once.
