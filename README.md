# BLIP

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/BLIP/blob/main/notebooks/BLIP_Experiment.ipynb)

## Overview

Generates a natural-language caption for an image using a pretrained vision-language model.

- **Task:** Image captioning
- **Pretrained checkpoint:** `Salesforce/blip-image-captioning-base`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/BLIP/blob/main/notebooks/BLIP_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Recorded sample caption (one image)

The supplied Colab run used `Salesforce/blip-image-captioning-base` on a green landscape photograph.

**Caption shown in the run:**

> a green field with rocks and grass in the fore

The screenshot shows the landscape image and the generated caption. [Saved Colab run Gist](https://gist.github.com/JohnJoel4/86efdfca61429d5b54ea9294aa24b632). The visible text ends at “fore”; this may be an incomplete final word, so it should be checked by rerunning the cell and inspecting the full output before treating the caption as final.

- **Checkpoint loading:** The screenshot shows the 990 MB `pytorch_model.bin` download/reconstruction completing and 473/473 weight-loading steps.
- **Observed output:** The caption identifies the green field, rocks, and grass visible in the image.
- **Evaluation status:** Qualitative single-image smoke test only. No captioning accuracy, BLEU, METEOR, or other dataset-level metric is claimed.

**Interpretation:** The caption captures prominent scene elements, but the visible result may be cut off at the end. Caption quality should be evaluated on multiple images with reference descriptions, and the complete decoded text should be confirmed.

## Limitations

Captions are generated descriptions, not verified facts; the model can omit details or hallucinate objects and relationships.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook contains a reproducible pretrained image-captioning workflow. A qualitative single-image observation is documented below; broader captioning evaluation remains future work.
