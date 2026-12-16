from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Partner(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='partner_profile')
    business_name = models.CharField(max_length=200)
    service_area_radius_km = models.FloatField(default=5.0)
    contact_number = models.CharField(max_length=15)
    instructions_text = models.TextField(blank=True)
    is_verified = models.BooleanField(default=False)
    average_rating = models.FloatField(default=0.0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.business_name


class WasteType(models.Model):
    name = models.CharField(max_length=80, unique=True)
    parent_category = models.CharField(max_length=40, blank=True)
    model_label = models.CharField(max_length=50, unique=True, null=True, blank=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'waste type'
        verbose_name_plural = 'waste types'

    def __str__(self):
        return self.name


class PartnerWasteCatalog(models.Model):
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, related_name='catalog')
    waste_type = models.ForeignKey(WasteType, on_delete=models.CASCADE, related_name='partner_offers')
    price_per_kg = models.DecimalField(max_digits=8, decimal_places=2)
    is_active = models.BooleanField(default=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['waste_type__name']
        constraints = [models.UniqueConstraint(fields=['partner', 'waste_type'], name='unique_partner_waste_offer')]

    def __str__(self):
        return f'{self.partner.business_name} · {self.waste_type.name}'
