from django.contrib import admin
from .models import Partner, WasteType, PartnerWasteCatalog
admin.site.register(Partner)
admin.site.register(WasteType)
admin.site.register(PartnerWasteCatalog)