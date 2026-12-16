from django import forms
from .models import PartnerWasteCatalog


class PartnerCatalogForm(forms.ModelForm):
    class Meta:
        model = PartnerWasteCatalog
        fields = ['waste_type', 'price_per_kg']
        widgets = {
            'waste_type': forms.Select(attrs={'class': 'field-input'}),
            'price_per_kg': forms.NumberInput(attrs={'class': 'field-input', 'min': '0', 'step': '0.01', 'placeholder': '0.00'}),
        }
        labels = {'price_per_kg': 'Price per kg (₹)'}
