from django.contrib import admin
from .models import WasteEntry


@admin.register(WasteEntry)
class WasteEntryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'predicted_type', 'confidence_score', 'status', 'created_at')
    list_filter = ('status', 'predicted_type')
    search_fields = ('user__username', 'predicted_type')
