# waste/classifier.py  (TEMPORARY - teammate ka model aane tak)
import random

LABELS = ['plastic_polythene', 'plastic_soft', 'plastic_hard', 'plastic_multilayer',
          'paper_cardboard', 'metal', 'glass', 'organic', 'ewaste', 'textile', 'clothes', 'composite']

def classify_image(image_file):
    label = random.choice(LABELS)
    return {'label': label, 'confidence': round(random.uniform(0.5, 0.95), 2),
            'is_composite': label == 'composite', 'low_confidence': False}