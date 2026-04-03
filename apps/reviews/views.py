from rest_framework import viewsets
from .models import Review
from .serializers import ReviewListSerializer

class ReviewViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewListSerializer
    