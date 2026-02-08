# model.py
import tensorflow as tf
from pathlib import Path

MODEL_PATH = Path("cnn_model.h5")  # pre-trained CNN model path

def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found at {MODEL_PATH}")
    model = tf.keras.models.load_model(MODEL_PATH)
    return model
