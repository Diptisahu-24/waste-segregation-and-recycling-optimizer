from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from partners.models import Partner
from waste.models import WasteEntry


class PickupRequest(models.Model):
    class Status(models.TextChoices):
        REQUESTED = 'requested', 'Requested'
        SCHEDULED = 'scheduled', 'Scheduled'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='pickup_requests')
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, related_name='pickup_requests')
    waste_entries = models.ManyToManyField(WasteEntry, blank=True, related_name='pickup_requests')
    waste_description = models.TextField(blank=True)
    quantity_kg = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    pickup_address = models.TextField(blank=True)
    request_date = models.DateField(auto_now_add=True)
    scheduled_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.REQUESTED)
    is_urgent_direct = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Request #{self.pk} · {self.partner.business_name}'


class Transaction(models.Model):
    pickup_request = models.OneToOneField(PickupRequest, on_delete=models.CASCADE, related_name='transaction')
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    points_awarded = models.PositiveIntegerField(default=0)
    date = models.DateTimeField(auto_now_add=True)


class Rating(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='partner_ratings')
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, related_name='ratings')
    stars = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['user', 'partner'], name='unique_user_partner_rating')]
        ordering = ['-created_at']
