"""
prediction.py
=============
Model inference module for AgriGuard AI.

Responsibilities:
  - Load the trained CNN model (cached so it loads only once per session)
  - Preprocess uploaded images to the model's expected format (128x128 RGB)
  - Return the top-3 predictions with class names and confidence percentages

Author  : Saket Raj
Course  : B.Tech AIML
College : BMS College of Engineering
"""

import numpy as np
import tensorflow as tf
import streamlit as st
from PIL import Image
import io

# ─── Class Labels (38 categories from PlantVillage dataset) ────────────────────
CLASS_NAMES = [
    'Apple - Apple Scab',
    'Apple - Black Rot',
    'Apple - Cedar Apple Rust',
    'Apple - Healthy',
    'Blueberry - Healthy',
    'Cherry - Powdery Mildew',
    'Cherry - Healthy',
    'Corn - Cercospora Leaf Spot',
    'Corn - Common Rust',
    'Corn - Northern Leaf Blight',
    'Corn - Healthy',
    'Grape - Black Rot',
    'Grape - Esca (Black Measles)',
    'Grape - Leaf Blight',
    'Grape - Healthy',
    'Orange - Huanglongbing (Citrus Greening)',
    'Peach - Bacterial Spot',
    'Peach - Healthy',
    'Bell Pepper - Bacterial Spot',
    'Bell Pepper - Healthy',
    'Potato - Early Blight',
    'Potato - Late Blight',
    'Potato - Healthy',
    'Raspberry - Healthy',
    'Soybean - Healthy',
    'Squash - Powdery Mildew',
    'Strawberry - Leaf Scorch',
    'Strawberry - Healthy',
    'Tomato - Bacterial Spot',
    'Tomato - Early Blight',
    'Tomato - Late Blight',
    'Tomato - Leaf Mold',
    'Tomato - Septoria Leaf Spot',
    'Tomato - Spider Mites',
    'Tomato - Target Spot',
    'Tomato - Yellow Leaf Curl Virus',
    'Tomato - Mosaic Virus',
    'Tomato - Healthy',
]

MODEL_PATH = "models/trained_model.keras"
INPUT_SIZE = (128, 128)   # Size expected by the trained CNN


@st.cache_resource(show_spinner="Loading AI model…")
def load_model():
    """
    Load the Keras CNN model from disk.

    Uses @st.cache_resource so the 94 MB model is loaded only ONCE per
    Streamlit session regardless of how many times the user navigates
    between pages or triggers predictions.

    Returns
    -------
    tf.keras.Model
        The loaded CNN model ready for inference.

    Raises
    ------
    FileNotFoundError
        If the model file is missing from the models/ directory.
    """
    try:
        model = tf.keras.models.load_model(MODEL_PATH)
        return model
    except Exception as exc:
        raise FileNotFoundError(
            f"Could not load model from '{MODEL_PATH}'. "
            f"Make sure trained_model.keras exists inside the models/ folder.\n"
            f"Original error: {exc}"
        )


def preprocess_image(uploaded_file) -> np.ndarray:
    """
    Convert an uploaded Streamlit file to a preprocessed NumPy batch.

    Processing pipeline (mirrors training preprocessing):
      1. Open with PIL to ensure RGB colour mode
      2. Resize to INPUT_SIZE (128×128) using bilinear resampling
      3. Convert to float32 array via img_to_array  (values 0–255)
      4. Wrap in a batch dimension → shape (1, 128, 128, 3)

    Parameters
    ----------
    uploaded_file : BytesIO-like
        The file object returned by st.file_uploader.

    Returns
    -------
    np.ndarray
        Preprocessed image batch ready for model.predict().
    """
    # Read raw bytes → PIL Image (ensures correct colour handling)
    img_bytes = uploaded_file.read()
    uploaded_file.seek(0)                   # reset pointer for reuse

    image = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    image = image.resize(INPUT_SIZE, Image.BILINEAR)

    # Convert to array and add batch dimension
    img_array = tf.keras.preprocessing.image.img_to_array(image)
    img_batch = np.expand_dims(img_array, axis=0)   # shape: (1, 128, 128, 3)
    return img_batch


def predict_top3(uploaded_file):
    """
    Run inference and return the top-3 predictions with confidence scores.

    The CNN's final layer uses softmax activation, so each output value is
    a probability in [0, 1].  We pick the three highest-probability classes
    to give users insight into model uncertainty.

    Parameters
    ----------
    uploaded_file : BytesIO-like
        Streamlit-uploaded image file.

    Returns
    -------
    list[dict]
        A list of 3 dicts (sorted highest→lowest confidence), each with:
          - "rank"       : int  (1, 2, or 3)
          - "class_name" : str  (full label, e.g. "Tomato - Early Blight")
          - "plant"      : str  (e.g. "Tomato")
          - "disease"    : str  (e.g. "Early Blight")
          - "confidence" : float (percentage, e.g. 97.83)
          - "is_healthy" : bool

    Raises
    ------
    RuntimeError
        If prediction fails for any reason.
    """
    model = load_model()
    img_batch = preprocess_image(uploaded_file)

    # Raw softmax output → probabilities for all 38 classes
    probabilities = model.predict(img_batch, verbose=0)[0]

    # Get indices of top-3 classes by probability (descending)
    top3_indices = np.argsort(probabilities)[::-1][:3]

    results = []
    for rank, idx in enumerate(top3_indices, start=1):
        full_name = CLASS_NAMES[idx]
        # Split "Plant - Condition" safely
        parts = full_name.split(" - ", 1)
        plant   = parts[0]
        disease = parts[1] if len(parts) > 1 else "Unknown"

        results.append({
            "rank"       : rank,
            "class_name" : full_name,
            "plant"      : plant,
            "disease"    : disease,
            "confidence" : round(float(probabilities[idx]) * 100, 2),
            "is_healthy" : "Healthy" in disease,
        })

    return results
