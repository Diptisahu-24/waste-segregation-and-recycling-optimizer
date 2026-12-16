from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class CustomerSignupForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'autocomplete': 'email', 'placeholder': 'you@example.com'}))
    phone_number = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': '+91 98765 43210'}))
    city = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Your city'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'phone_number', 'city', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.CUSTOMER
        if commit:
            user.save()
        return user


class PartnerSignupForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'autocomplete': 'email', 'placeholder': 'you@example.com'}))
    phone_number = forms.CharField(required=True, widget=forms.TextInput(attrs={'placeholder': '+91 98765 43210'}))
    city = forms.CharField(required=True, widget=forms.TextInput(attrs={'placeholder': 'Your service city'}))
    business_name = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'placeholder': 'Business name'}))
    contact_number = forms.CharField(max_length=15, widget=forms.TextInput(attrs={'placeholder': '+91 98765 43210'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'phone_number', 'city', 'business_name', 'contact_number', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.PARTNER
        if commit:
            user.save()
        return user
