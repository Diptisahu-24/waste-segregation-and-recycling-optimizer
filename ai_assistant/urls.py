from django.urls import path
from . import views

urlpatterns = [
    path('', views.waste_prediction, name='assistant'),
]
