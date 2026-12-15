
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Partner, WasteType, PartnerWasteCatalog
from .utils import haversine

def search_partners(request):
    q = request.GET.get('q', '').strip()
    results = []
    if q:
        types = WasteType.objects.filter(Q(name__icontains=q) | Q(parent_category__icontains=q))
        # user ki location: browser se, warna profile se
        try:
            lat, lng = float(request.GET.get('lat')), float(request.GET.get('lng'))
        except (TypeError, ValueError):
            lat = lng = None
            if request.user.is_authenticated and request.user.latitude:
                lat, lng = request.user.latitude, request.user.longitude

        catalogs = PartnerWasteCatalog.objects.filter(
            waste_type__in=types, is_active=True, partner__is_verified=True
        ).select_related('partner', 'partner__user', 'waste_type')

        for c in catalogs:
            u = c.partner.user
            dist = None
            if lat is not None and u.latitude is not None:
                dist = round(haversine(lat, lng, u.latitude, u.longitude), 1)
            results.append({'catalog': c, 'partner': c.partner, 'distance': dist})
        results.sort(key=lambda r: (r['distance'] is None, r['distance'] or 0))
    return render(request, 'partners/search.html', {'q': q, 'results': results})


def partner_detail(request, pk):
    partner = get_object_or_404(Partner, pk=pk, is_verified=True)
    return render(request, 'partners/detail.html', {'partner': partner})
