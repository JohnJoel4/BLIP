import torch, gradio as gr
from transformers import BlipProcessor, BlipForConditionalGeneration

device = "cuda" if torch.cuda.is_available() else "cpu"
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device).eval()

def caption(image):
    if image is None:
        return ""
    inputs = processor(image.convert("RGB"), return_tensors="pt").to(device)
    with torch.inference_mode():
        ids = model.generate(**inputs, max_new_tokens=40)
    return processor.decode(ids[0], skip_special_tokens=True)

gr.Interface(caption, gr.Image(type="pil"), gr.Textbox(label="Generated caption"),
             title="BLIP Image Captioning").launch()
