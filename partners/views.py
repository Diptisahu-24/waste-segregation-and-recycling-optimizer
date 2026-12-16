from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from accounts.models import User
from .forms import PartnerCatalogForm
from .models import Partner, PartnerWasteCatalog, WasteType
from .utils import haversine


def search_partners(request):
    query = request.GET.get('q', '').strip()
    catalogs = PartnerWasteCatalog.objects.filter(
        is_active=True,
        partner__is_verified=True,
    ).select_related('partner', 'partner__user', 'waste_type')
    if query:
        catalogs = catalogs.filter(
            Q(waste_type__name__icontains=query)
            | Q(waste_type__parent_category__icontains=query)
            | Q(waste_type__model_label__icontains=query)
        )

    try:
        latitude = float(request.GET.get('lat'))
        longitude = float(request.GET.get('lng'))
    except (TypeError, ValueError):
        latitude = longitude = None
        if request.user.is_authenticated and request.user.latitude is not None and request.user.longitude is not None:
            latitude, longitude = request.user.latitude, request.user.longitude

    grouped = {}
    for catalog in catalogs:
        partner = catalog.partner
        if partner.pk not in grouped:
            distance = None
            if latitude is not None and partner.user.latitude is not None and partner.user.longitude is not None:
                distance = round(haversine(latitude, longitude, partner.user.latitude, partner.user.longitude), 1)
            grouped[partner.pk] = {'partner': partner, 'catalog': [], 'distance': distance}
        grouped[partner.pk]['catalog'].append(catalog)

    results = sorted(grouped.values(), key=lambda item: (item['distance'] is None, item['distance'] or 0, item['partner'].business_name.lower()))
    return render(request, 'partners/search.html', {
        'q': query,
        'results': results,
        'partner_count': len(results),
        'waste_types': WasteType.objects.all(),
    })


def partner_detail(request, pk):
    partner = get_object_or_404(Partner, pk=pk, is_verified=True)
    catalogs = partner.catalog.filter(is_active=True).select_related('waste_type')
    return render(request, 'partners/detail.html', {'partner': partner, 'catalogs': catalogs})


@login_required
def partner_dashboard(request):
    if request.user.role != User.Role.PARTNER:
        messages.error(request, 'This dashboard is for recycling partners.')
        return redirect('dashboard')
    partner = get_object_or_404(Partner, user=request.user)
    form = PartnerCatalogForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        offer, created = PartnerWasteCatalog.objects.update_or_create(
            partner=partner,
            waste_type=form.cleaned_data['waste_type'],
            defaults={'price_per_kg': form.cleaned_data['price_per_kg'], 'is_active': True},
        )
        messages.success(request, 'Material offer added.' if created else 'Material offer updated.')
        return redirect('partner_dashboard')
    context = {
        'partner': partner,
        'form': form,
        'catalog': partner.catalog.select_related('waste_type'),
        'open_requests': partner.pickup_requests.exclude(status__in=['completed', 'cancelled']).select_related('user')[:6],
        'open_count': partner.pickup_requests.exclude(status__in=['completed', 'cancelled']).count(),
    }
    return render(request, 'partners/dashboard.html', context)
