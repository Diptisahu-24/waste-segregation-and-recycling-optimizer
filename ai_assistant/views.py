import logging
from pathlib import Path

from django.contrib import messages
from django.core.files.storage import default_storage
from django.shortcuts import render
from waste.models import WasteEntry
from .predict import predict_waste

logger = logging.getLogger(__name__)
MAX_IMAGE_SIZE = 10 * 1024 * 1024
ALLOWED_IMAGE_SUFFIXES = {'.jpg', '.jpeg', '.png', '.webp'}
DISPOSAL_TIPS = {
    'glass': 'Empty and rinse glass containers, then take them to a glass collection point.',
    'metal': 'Rinse metal cans and containers. Keep sharp edges contained before recycling.',
    'organic': 'Keep food and garden waste separate for a local composting or wet-waste collection.',
    'other': 'This item may need special handling. Check your local waste rules before disposal.',
    'paper': 'Keep paper dry and clean, then place it in a paper and cardboard recycling stream.',
    'plastic': 'Empty and rinse the item. Check the resin mark and your local collection rules.',
}


def waste_prediction(request):
    context = {}
    if request.method == 'POST':
        uploaded_image = request.FILES.get('waste_image')
        if uploaded_image is None:
            context['error'] = 'Choose an image to analyze.'
        elif Path(uploaded_image.name).suffix.lower() not in ALLOWED_IMAGE_SUFFIXES:
            context['error'] = 'Use a JPG, PNG or WebP image.'
        elif uploaded_image.size > MAX_IMAGE_SIZE:
            context['error'] = 'Images must be smaller than 10 MB.'
        else:
            try:
                image_path = default_storage.save(f'waste_images/{Path(uploaded_image.name).name}', uploaded_image)
                result = predict_waste(default_storage.path(image_path))
                result['recommendation'] = DISPOSAL_TIPS.get(result['category'].lower(), DISPOSAL_TIPS['other'])
                context.update(result=result, image_url=default_storage.url(image_path))
                if request.user.is_authenticated:
                    WasteEntry.objects.create(
                        user=request.user,
                        image=image_path,
                        predicted_type=result['category'],
                        confidence_score=result['confidence'],
                    )
                    messages.success(request, 'Your classification has been saved to your history.')
            except ValueError as error:
                context['error'] = str(error)
            except Exception:
                logger.exception('Waste image classification failed')
                context['error'] = 'We could not analyze that image. Try a clear, well-lit JPG, PNG or WebP photo.'
    return render(request, 'ai_assistant/upload.html', context)
