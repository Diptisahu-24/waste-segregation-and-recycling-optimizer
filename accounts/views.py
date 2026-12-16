from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import redirect, render
from partners.models import Partner
from requests_app.models import PickupRequest
from waste.models import WasteEntry
from .forms import CustomerSignupForm, PartnerSignupForm
from .models import User


def customer_signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = CustomerSignupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Your Smart Waste account is ready. Let’s give your waste a second life.')
        return redirect('customer_dashboard')
    return render(request, 'accounts/signup.html', {'form': form, 'account_type': 'customer'})


def partner_signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = PartnerSignupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            user = form.save()
            Partner.objects.create(
                user=user,
                business_name=form.cleaned_data['business_name'],
                contact_number=form.cleaned_data['contact_number'],
            )
        login(request, user)
        messages.success(request, 'Your partner profile is set up and awaiting verification.')
        return redirect('partner_dashboard')
    return render(request, 'accounts/signup.html', {'form': form, 'account_type': 'partner'})


@login_required
def dashboard(request):
    if request.user.role == User.Role.PARTNER:
        return redirect('partner_dashboard')
    return redirect('customer_dashboard')


@login_required
def customer_dashboard(request):
    entries = WasteEntry.objects.filter(user=request.user)
    pickups = PickupRequest.objects.filter(user=request.user).select_related('partner')
    context = {
        'entries': entries[:5],
        'pickup_requests': pickups[:5],
        'classified_count': entries.count(),
        'active_pickups': pickups.exclude(status__in=[PickupRequest.Status.COMPLETED, PickupRequest.Status.CANCELLED]).count(),
        'recycled_kg': sum(entry.quantity_kg or 0 for entry in entries.filter(status=WasteEntry.Status.COMPLETED)),
    }
    return render(request, 'accounts/customer_dashboard.html', context)
