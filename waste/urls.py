from django.urls import path
from . import views

urlpatterns = [
    path('', views.waste_history, name='waste_history'),
]
