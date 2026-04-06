from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from .models import Tour
from .serializers import TourListSerializer, TourDetailSerializer
from .filters import TourFilter

class TourViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tour.objects.all()
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = TourFilter
    ordering_fields = ['rating', 'created_at']
    ordering = ['rating']  


    @extend_schema(
        parameters=[
            OpenApiParameter(
                'ordering',
                OpenApiTypes.STR,
                description='Сортировка',
                enum=['rating', '-rating', 'created_at', '-created_at']
            ),
        ]
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    def get_serializer_class(self):
        if self.action == 'list':
            return TourListSerializer
        return TourDetailSerializer