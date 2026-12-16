from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class EcoCycleUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'city', 'is_active')
    list_filter = ('role', 'city', 'is_active')
    fieldsets = UserAdmin.fieldsets + (('EcoCycle profile', {'fields': ('role', 'phone_number', 'city', 'latitude', 'longitude')}),)
