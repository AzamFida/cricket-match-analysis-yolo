import streamlit as st
from src.model import load_model
from src.video_processor import process_video

# Page configuration
st.set_page_config(
    page_title="Cricket Match Analysis AI",
    page_icon="🏏",
    layout="wide"
)

st.title("🏏 Cricket Match Analysis AI")
st.write("YOLO-based Cricket Object Detection")

model = load_model()

# Sidebar
st.sidebar.title("⚙️ Detection Settings")

confidence = st.sidebar.slider(
    "Confidence Threshold",
    0.1,
    1.0,
    0.5,
    0.05
)

# Upload
uploaded_video = st.file_uploader(
    "Upload a cricket video",
    type=["mp4", "avi", "mov", "mkv"]
)

if uploaded_video:

    st.video(uploaded_video)

    if st.button("🚀 Analyze Video"):

        output_path, statistics = process_video(
            uploaded_video,
            model,
            confidence
        )

        st.success("Video analysis completed!")

        with open(output_path, "rb") as video:
            video_bytes = video.read()

        st.video(video_bytes)

        st.download_button(
            "⬇️ Download Annotated Video",
            video_bytes,
            "cricket_analysis.mp4",
            "video/mp4"
        )