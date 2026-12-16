from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import WasteEntry


@login_required
def waste_history(request):
    entries = WasteEntry.objects.filter(user=request.user)
    return render(request, 'waste/history.html', {'entries': entries})
