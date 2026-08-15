from django.urls import path
from core import views
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView


urlpatterns = [
    path('musiqa' , views.MusiqaListCreateAPIView.as_view() , name = 'musiqa'),
    path('musiqa/<int:pk>' , views.MusiqaRetrieveUpdateDestroyAPIView.as_view() , name = 'musiqa'),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    # Optional UI:
    path('api/docs', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

]

