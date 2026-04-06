from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter

from apps.tours.views import TourViewSet
from apps.reviews.views import ReviewViewSet
from apps.places.views import PlaceViewSet
from apps.site_content.views import VideoViewSet
from apps.site_content.views import ContactInfoView, ContentView, AboutUsView
from drf_spectacular.views import SpectacularAPIView, SpectacularJSONAPIView, SpectacularSwaggerView

router = DefaultRouter()
router.register(r'tours', TourViewSet, basename='tours')
router.register(r'places', PlaceViewSet, basename='places')
router.register(r'reviews', ReviewViewSet, basename='reviews')
router.register(r'videos', VideoViewSet, basename='videos')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/contacts/', ContactInfoView.as_view()),
    path('api/content/', ContentView.as_view()),
    path('api/about/', AboutUsView.as_view()),
    path('api/schema/json/', SpectacularJSONAPIView.as_view(), name='schema-json'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema-json'), name='swagger-ui')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)