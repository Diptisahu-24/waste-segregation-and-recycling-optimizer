from django.contrib import admin
from .models import PickupRequest, Transaction, Rating
admin.site.register(PickupRequest)
admin.site.register(Transaction)
admin.site.register(Rating)