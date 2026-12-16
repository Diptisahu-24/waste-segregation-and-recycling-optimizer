from django.urls import path
from . import views

urlpatterns = [
    path('', views.search_partners, name='search'),
    path('dashboard/', views.partner_dashboard, name='partner_dashboard'),
    path('<int:pk>/', views.partner_detail, name='partner_detail'),
]
