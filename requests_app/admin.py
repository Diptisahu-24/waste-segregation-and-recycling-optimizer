from django.contrib import admin
from .models import PickupRequest, Rating, Transaction


@admin.register(PickupRequest)
class PickupRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'partner', 'status', 'request_date', 'scheduled_date')
    list_filter = ('status', 'request_date')
    search_fields = ('user__username', 'partner__business_name', 'waste_description')


admin.site.register(Transaction)
admin.site.register(Rating)
