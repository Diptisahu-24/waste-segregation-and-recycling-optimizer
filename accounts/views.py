#from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomerSignupForm, PartnerSignupForm

def customer_signup(request):
    if request.method == 'POST':
        form = CustomerSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('customer_dashboard')
    else:
        form = CustomerSignupForm()
    return render(request, 'accounts/customer_signup.html', {'form': form})


def partner_signup(request):
    if request.method == 'POST':
        form = PartnerSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('partner_setup')  # business profile complete karne ke liye redirect
    else:
        form = PartnerSignupForm()
    return render(request, 'accounts/partner_signup.html', {'form': form})

from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    if request.user.role == 'partner':
        return redirect('partner_dashboard')
    if request.user.role == 'customer':
        return redirect('customer_dashboard')
    return redirect('/admin/')