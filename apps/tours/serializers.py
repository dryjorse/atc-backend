from rest_framework import serializers
from .models import Tour, TourImage

class TourImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = TourImage
        fields = ['id', 'image']

class TourListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tour
        fields = ['id', 'name', 'description', 'main_image', 'duration', 'season_start', 'season_end', 'price', 'region']  

class TourDetailSerializer(serializers.ModelSerializer):
    images = TourImageSerializer(many=True, read_only=True)

    class Meta:
        model = Tour
        fields = ['id', 'name', 'description', 'main_image', 'images', 'duration', 'season_start', 'season_end', 'price', 'region']