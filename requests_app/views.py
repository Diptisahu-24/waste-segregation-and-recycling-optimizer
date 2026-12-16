from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from accounts.models import User
from partners.models import Partner
from .forms import PickupRequestForm
from .models import PickupRequest


@login_required
def new_pickup_request(request, partner_id):
    if request.user.role != User.Role.CUSTOMER:
        messages.error(request, 'Sign in as a customer to request a pickup.')
        return redirect('dashboard')
    partner = get_object_or_404(Partner, pk=partner_id, is_verified=True)
    form = PickupRequestForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        pickup = form.save(commit=False)
        pickup.user = request.user
        pickup.partner = partner
        pickup.save()
        messages.success(request, f'Pickup request sent to {partner.business_name}.')
        return redirect('my_requests')
    return render(request, 'requests_app/new.html', {'form': form, 'partner': partner})


@login_required
def my_requests(request):
    if request.user.role == User.Role.PARTNER:
        requests = PickupRequest.objects.filter(partner__user=request.user).select_related('user', 'partner')
        title = 'Pickup requests'
    else:
        requests = PickupRequest.objects.filter(user=request.user).select_related('partner')
        title = 'Your pickup requests'
    return render(request, 'requests_app/list.html', {'pickup_requests': requests, 'page_title': title})


@login_required
def update_request_status(request, pk):
    pickup = get_object_or_404(PickupRequest.objects.select_related('partner'), pk=pk)
    if request.method != 'POST' or request.user.role != User.Role.PARTNER or pickup.partner.user_id != request.user.id:
        messages.error(request, 'You cannot update this pickup request.')
        return redirect('my_requests')
    new_status = request.POST.get('status')
    transitions = {
        PickupRequest.Status.REQUESTED: {PickupRequest.Status.SCHEDULED, PickupRequest.Status.CANCELLED},
        PickupRequest.Status.SCHEDULED: {PickupRequest.Status.COMPLETED, PickupRequest.Status.CANCELLED},
        PickupRequest.Status.COMPLETED: set(),
        PickupRequest.Status.CANCELLED: set(),
    }
    if new_status in transitions[pickup.status]:
        pickup.status = new_status
        pickup.save(update_fields=['status'])
        messages.success(request, 'Pickup status updated.')
    else:
        messages.error(request, 'That status change is not available.')
    return redirect('my_requests')
