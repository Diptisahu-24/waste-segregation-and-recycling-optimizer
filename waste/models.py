from django.db import models
from accounts.models import User

class WasteEntry(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        SCHEDULED = 'scheduled', 'Scheduled'
        COMPLETED = 'completed', 'Completed'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='waste_entries')
    image = models.ImageField(upload_to='waste_images/', null=True, blank=True)
    predicted_type = models.CharField(max_length=50, blank=True)
    confidence_score = models.FloatField(null=True, blank=True)
    is_composite = models.BooleanField(default=False)
    quantity_kg = models.FloatField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.predicted_type or 'Unclassified'}"