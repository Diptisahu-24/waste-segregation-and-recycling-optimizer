from django.urls import path
from . import views

urlpatterns = [
    path('', views.my_requests, name='my_requests'),
    path('new/<int:partner_id>/', views.new_pickup_request, name='new_pickup_request'),
    path('<int:pk>/status/', views.update_request_status, name='update_request_status'),
]
