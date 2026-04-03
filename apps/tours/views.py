from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Tour
from .serializers import TourListSerializer, TourDetailSerializer
from .filters import TourFilter

class TourViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tour.objects.all()
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = TourFilter
    ordering_fields = ['rating', 'created_at']
    ordering = ['rating']  

    def get_queryset(self):
        return Tour.objects.all()

    def get_serializer_class(self):
        if self.action == 'list':
            return TourListSerializer
        return TourDetailSerializer