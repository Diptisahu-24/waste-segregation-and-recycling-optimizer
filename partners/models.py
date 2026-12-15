from django.db import models
from accounts.models import User

class Partner(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='partner_profile')
    business_name = models.CharField(max_length=200)
    service_area_radius_km = models.FloatField(default=5.0)
    contact_number = models.CharField(max_length=15)
    instructions_text = models.TextField(blank=True, help_text="Guidelines for users, e.g. 'rinse plastic before handover'")
    is_verified = models.BooleanField(default=False)
    average_rating = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.business_name


class WasteType(models.Model):
    name = models.CharField(max_length=50, unique=True)
    parent_category = models.CharField(max_length=30, blank=True)
    model_label = models.CharField(max_length=50, unique=True, null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.parent_category})" if self.parent_category else self.name

class PartnerWasteCatalog(models.Model):
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, related_name='catalog')
    waste_type = models.ForeignKey(WasteType, on_delete=models.CASCADE)
    price_per_kg = models.DecimalField(max_digits=8, decimal_places=2)
    is_active = models.BooleanField(default=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('partner', 'waste_type')

    def __str__(self):
        return f"{self.partner.business_name} - {self.waste_type.name} (₹{self.price_per_kg}/kg)"


latitude = models.FloatField(null=True, blank=True)
longitude = models.FloatField(null=True, blank=True)    