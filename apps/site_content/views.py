from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets
from drf_spectacular.utils import extend_schema
from .models import ContactInfo, Content, AboutUs, Video
from .serializers import ContactInfoSerializer, ContentSerializer, AboutUsSerializer, VideoSerializer

class ContactInfoView(APIView):
    @extend_schema(responses=ContactInfoSerializer, tags=['site-content'])
    def get(self, request):
        obj = ContactInfo.get()
        serializer = ContactInfoSerializer(obj)
        return Response(serializer.data)

class ContentView(APIView):
    @extend_schema(responses=ContentSerializer, tags=['site-content'])
    def get(self, request):
        obj = Content.get()
        serializer = ContentSerializer(obj)
        return Response(serializer.data)

class AboutUsView(APIView):
    @extend_schema(responses=AboutUsSerializer, tags=['site-content'])
    def get(self, request):
        obj = AboutUs.get()
        serializer = AboutUsSerializer(obj)
        return Response(serializer.data)

class VideoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Video.objects.all()
    serializer_class = VideoSerializer