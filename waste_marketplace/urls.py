from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from ai_assistant.views import waste_prediction
from waste_marketplace import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('accounts/', include('accounts.urls')),
    path('partners/', include('partners.urls')),
    path('requests/', include('requests_app.urls')),
    path('waste/', include('waste.urls')),
    path('assistant/', include('ai_assistant.urls')),
    path('predict/', waste_prediction, name='waste_prediction'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
