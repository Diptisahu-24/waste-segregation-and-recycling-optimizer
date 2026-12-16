from pathlib import Path
import tempfile

from ai_assistant.predict import predict_waste


def classify_image(image_file):
    """Classify an uploaded image with the project’s trained local model."""
    if isinstance(image_file, (str, Path)):
        result = predict_waste(str(image_file))
    else:
        suffix = Path(getattr(image_file, 'name', 'waste-image.png')).suffix or '.png'
        with tempfile.NamedTemporaryFile(suffix=suffix) as temporary_image:
            if hasattr(image_file, 'chunks'):
                for chunk in image_file.chunks():
                    temporary_image.write(chunk)
            else:
                temporary_image.write(image_file.read())
            temporary_image.flush()
            result = predict_waste(temporary_image.name)

    confidence = float(result['confidence']) / 100
    return {
        'label': result['category'],
        'confidence': round(confidence, 4),
        'is_composite': False,
        'low_confidence': confidence < 0.5,
    }
