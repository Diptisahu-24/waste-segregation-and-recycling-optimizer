import json
from functools import lru_cache
from pathlib import Path

from PIL import Image, UnidentifiedImageError

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / 'ml' / 'saved_model' / 'waste6_mobilenetv2_finetuned.keras'
CLASS_NAMES_PATH = BASE_DIR / 'ml' / 'saved_model' / 'waste6_class_names.json'
IMAGE_SIZE = (224, 224)


@lru_cache(maxsize=1)
def _load_model_and_labels():
    import tensorflow as tf

    model = tf.keras.models.load_model(MODEL_PATH)
    with CLASS_NAMES_PATH.open('r', encoding='utf-8') as file:
        labels = json.load(file)
    return model, labels


def predict_waste(image_path):
    """Return the trained model's best waste label and confidence percentage."""
    import numpy as np

    model, class_names = _load_model_and_labels()
    try:
        with Image.open(image_path) as source:
            image = source.convert('RGB').resize(IMAGE_SIZE)
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError('The uploaded file is not a readable image.') from exc

    image_array = np.asarray(image, dtype=np.float32)[None, ...]
    probabilities = model.predict(image_array, verbose=0)[0]
    predicted_index = int(np.argmax(probabilities))
    return {
        'category': class_names[predicted_index],
        'confidence': round(float(probabilities[predicted_index]) * 100, 2),
    }
