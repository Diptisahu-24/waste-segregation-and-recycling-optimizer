from django.contrib import admin
from .models import Partner, PartnerWasteCatalog, WasteType


class CatalogInline(admin.TabularInline):
    model = PartnerWasteCatalog
    extra = 0


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('business_name', 'user', 'is_verified', 'average_rating', 'service_area_radius_km')
    list_filter = ('is_verified',)
    search_fields = ('business_name', 'user__username', 'user__city')
    inlines = [CatalogInline]


@admin.register(WasteType)
class WasteTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent_category', 'model_label')
    search_fields = ('name', 'parent_category', 'model_label')
