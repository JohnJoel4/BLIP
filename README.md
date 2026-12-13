---
title: BLIP
emoji: 🖼️
colorFrom: blue
colorTo: indigo
sdk: gradio
app_file: app.py
pinned: false
---

# BLIP

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/BLIP/blob/main/notebooks/experiment.ipynb)

## Overview

Generates a natural-language caption for an image using a pretrained vision-language model.

- **Task:** Image captioning
- **Pretrained checkpoint:** `Salesforce/blip-image-captioning-base`
- **Training:** No training or fine-tuning; inference with pretrained weights.
- **Notebook:** [Open the experiment in Google Colab](https://colab.research.google.com/github/JohnJoel4/BLIP/blob/main/notebooks/experiment.ipynb)

## Run the notebook

1. Open the Colab badge above.
2. Select a GPU runtime when recommended.
3. Run the cells from top to bottom.
4. Try different images and record output quality and limitations.

## Run the interactive demo locally

```bash
pip install -r requirements.txt
python app.py
```

The Gradio entry point is prepared for a Hugging Face Gradio Space. A live Space URL will be added after deployment succeeds; no live URL is claimed yet.

## Limitations

Captions are generated descriptions, not verified facts; the model can omit details or hallucinate objects and relationships.

## Model source

The checkpoint is loaded from its upstream model repository at runtime. Review its model card, terms, and license before redistribution or commercial use.
