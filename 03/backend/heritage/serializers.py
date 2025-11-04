from rest_framework import serializers
from .models import HeritageCategory, Inheritor, HeritageProject, Resource, Interaction

class HeritageCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = HeritageCategory
        fields = '__all__'

class InheritorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inheritor
        fields = '__all__'

class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = '__all__'

class HeritageProjectSerializer(serializers.ModelSerializer):
    category = HeritageCategorySerializer(read_only=True)
    inheritor = InheritorSerializer(read_only=True)
    resources = serializers.SerializerMethodField()
    class Meta:
        model = HeritageProject
        fields = ('id','name','category','region','origin','history','status','inheritor','resources','created_at')
    def get_resources(self, obj):
        qs = obj.resource_set.all()
        return ResourceSerializer(qs, many=True).data

class InteractionSerializer(serializers.ModelSerializer):
    user_display = serializers.CharField(source='user.username', read_only=True)
    class Meta:
        model = Interaction
        fields = '__all__'
