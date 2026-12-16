from django import forms
from django.utils import timezone
from .models import PickupRequest


class PickupRequestForm(forms.ModelForm):
    class Meta:
        model = PickupRequest
        fields = ['waste_description', 'quantity_kg', 'pickup_address', 'scheduled_date']
        widgets = {
            'waste_description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Tell the recycler what you have (for example: clean glass bottles and jars).'}),
            'quantity_kg': forms.NumberInput(attrs={'min': '0.1', 'step': '0.1', 'placeholder': 'Approximate weight'}),
            'pickup_address': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Street, area, city and any pickup notes'}),
            'scheduled_date': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'waste_description': 'What would you like collected?',
            'quantity_kg': 'Estimated quantity (kg)',
            'pickup_address': 'Pickup address',
            'scheduled_date': 'Preferred date',
        }

    def clean_scheduled_date(self):
        value = self.cleaned_data.get('scheduled_date')
        if value and value < timezone.localdate():
            raise forms.ValidationError('Choose today or a future date.')
        return value
