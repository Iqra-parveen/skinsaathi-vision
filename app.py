"""SkinSaathi Vision: Gradio demo. All the logic lives in src/predict.py."""
import time

import gradio as gr
from PIL import ImageOps

from src import predict

predict._load_models()      # load once at start, so the first user is not slow


def run(image):
    start = time.time()
    if image is not None:
        image = ImageOps.exif_transpose(image)       # fix phone photo rotation
    r = predict.analyze(image)
    seconds = round(time.time() - start, 2)

    if r["status"] != "ok":
        return f"⚠️ {r['message']}", "", r["disclaimer"]

    summary = (
        f"Skin type: {r['skin_type']} ({r['skin_conf']:.0%} sure)\n"
        f"Acne: {r['acne']} ({r['acne_conf']:.0%} sure)\n"
        f"Time taken: {seconds} seconds"
    )
    return summary, r["tips"], r["disclaimer"]


with gr.Blocks(title="SkinSaathi Vision") as demo:
    gr.Markdown(
        "# SkinSaathi Vision\n"
        "Upload or take a clear photo of your face in daylight, with no filter. "
        "This tool gives guidance only. It is not a medical diagnosis."
    )
    with gr.Row():
        with gr.Column():
            photo = gr.Image(type="pil", sources=["upload", "webcam"],
                             label="Your photo", height=320)
            with gr.Row():
                clear_btn = gr.Button("Clear")
                go_btn = gr.Button("Analyse", variant="primary")
        with gr.Column():
            result = gr.Textbox(label="Result", lines=4)
            tips = gr.Textbox(label="Care tips", lines=5)
            note = gr.Textbox(label="Please note", lines=2)

    go_btn.click(run, inputs=photo, outputs=[result, tips, note])
    clear_btn.click(lambda: (None, "", "", ""), outputs=[photo, result, tips, note])

if __name__ == "__main__":
    demo.launch()