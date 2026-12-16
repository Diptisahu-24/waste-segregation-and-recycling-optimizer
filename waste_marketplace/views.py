from django.shortcuts import render
from accounts.models import User
from partners.models import Partner
from waste.models import WasteEntry


def home(request):
    context = {
        'partner_count': Partner.objects.filter(is_verified=True).count(),
        'material_count': WasteEntry.objects.count(),
        'recovered_weight': sum(
            entry.quantity_kg or 0
            for entry in WasteEntry.objects.filter(status=WasteEntry.Status.COMPLETED)
        ),
        'user_count': User.objects.count(),
    }
    return render(request, 'home.html', context)
