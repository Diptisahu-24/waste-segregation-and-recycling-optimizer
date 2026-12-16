from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator


class WasteEntry(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Ready for pickup'
        SCHEDULED = 'scheduled', 'Pickup scheduled'
        COMPLETED = 'completed', 'Recycled'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='waste_entries')
    image = models.ImageField(upload_to='waste_images/', null=True, blank=True)
    predicted_type = models.CharField(max_length=80, blank=True)
    confidence_score = models.FloatField(null=True, blank=True)
    is_composite = models.BooleanField(default=False)
    quantity_kg = models.FloatField(null=True, blank=True, validators=[MinValueValidator(0)])
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} · {self.predicted_type or "Unclassified"}'
