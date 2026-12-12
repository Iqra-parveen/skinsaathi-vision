"""SkinSaathi Vision: Streamlit demo. All the logic lives in src/predict.py."""
import platform
import time
from importlib.metadata import PackageNotFoundError, version

import streamlit as st
from PIL import Image, ImageOps

st.set_page_config(page_title="SkinSaathi Vision", page_icon="🧴", layout="wide")


@st.cache_resource
def load_predictor():
    from src import predict
    predict._load_models()          # load the models once, not on every click
    return predict


predict = load_predictor()

st.title("SkinSaathi Vision")
st.write(
    "Upload or take a clear photo of your face in daylight, with no filter. "
    "This tool gives guidance only. It is not a medical diagnosis."
)
st.caption("Photos are processed in memory and are not saved by this app.")

left, right = st.columns(2)

with left:
    tab_up, tab_cam = st.tabs(["Upload a photo", "Use camera"])
    with tab_up:
        uploaded = st.file_uploader("Choose a photo", type=["jpg", "jpeg", "png"])
    with tab_cam:
        camera = st.camera_input("Take a photo")

    source = camera if camera is not None else uploaded
    image = None
    if source is not None:
        try:
            image = ImageOps.exif_transpose(Image.open(source))
        except Exception:
            st.error("Could not read this file. Please use a normal JPG or PNG photo.")
    if image is not None:
        st.image(image, width=300)

    analyse = st.button("Analyse", type="primary")

with right:
    st.subheader("Result")
    if analyse:
        if source is None:
            st.warning("Please add a photo first.")
        elif image is not None:
            with st.spinner("Analysing..."):
                start = time.time()
                r = predict.analyze(image)
                seconds = round(time.time() - start, 2)

            if r["status"] != "ok":
                st.warning(r["message"])
            else:
                st.write(f"**Skin type:** {r['skin_type']} ({r['skin_conf']:.0%} sure)")
                st.write(f"**Acne:** {r['acne']} ({r['acne_conf']:.0%} sure)")
                st.write(f"**Time taken:** {seconds} seconds")
                st.subheader("Care tips")
                st.write(r["tips"])
            st.info(r["disclaimer"])

# Library versions, so the report can state what the hosted app runs on
with st.expander("About this app (library versions)"):
    package_names = ["streamlit", "tensorflow-cpu", "tensorflow", "keras",
                     "numpy", "pillow", "opencv-python-headless"]
    lines = [f"Python {platform.python_version()}"]
    for name in package_names:
        try:
            lines.append(f"{name} {version(name)}")
        except PackageNotFoundError:
            pass
    st.code("\n".join(lines))