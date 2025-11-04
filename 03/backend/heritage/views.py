from rest_framework import viewsets, permissions, filters
from .models import HeritageCategory, Inheritor, HeritageProject, Resource, Interaction
from .serializers import HeritageCategorySerializer, InheritorSerializer, HeritageProjectSerializer, ResourceSerializer, InteractionSerializer
from django_filters.rest_framework import DjangoFilterBackend

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = HeritageCategory.objects.all().order_by('id')
    serializer_class = HeritageCategorySerializer
    permission_classes = [permissions.AllowAny]

class InheritorViewSet(viewsets.ModelViewSet):
    queryset = Inheritor.objects.all().order_by('-id')
    serializer_class = InheritorSerializer
    permission_classes = [permissions.AllowAny]

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = HeritageProject.objects.all().order_by('-created_at')
    serializer_class = HeritageProjectSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category','region']
    search_fields = ['name','region','origin']
    permission_classes = [permissions.AllowAny]

class ResourceViewSet(viewsets.ModelViewSet):
    queryset = Resource.objects.all().order_by('-upload_time')
    serializer_class = ResourceSerializer
    permission_classes = [permissions.AllowAny]

class InteractionViewSet(viewsets.ModelViewSet):
    queryset = Interaction.objects.all().order_by('-created_at')
    serializer_class = InteractionSerializer
    permission_classes = [permissions.AllowAny]
