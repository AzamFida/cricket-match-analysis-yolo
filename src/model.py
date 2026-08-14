import os
import streamlit as st
from ultralytics import YOLO

MODEL_PATH = "models/yolo-05.pt"


@st.cache_resource
def load_model():

    if not os.path.exists(MODEL_PATH):
        st.error(
            f"Model not found: {MODEL_PATH}"
        )
        st.stop()

    return YOLO(MODEL_PATH)