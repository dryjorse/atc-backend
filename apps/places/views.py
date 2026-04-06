from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Place
from .serializers import PlaceListSerializer, PlaceDetailSerializer

class PlaceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Place.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['region']

    def get_serializer_class(self):
        if self.action == 'list':
            return PlaceListSerializer
        return PlaceDetailSerializer