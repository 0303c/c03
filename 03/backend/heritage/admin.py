from django.contrib import admin
from .models import HeritageCategory, Inheritor, HeritageProject, Resource, Interaction

admin.site.register(HeritageCategory)
admin.site.register(Inheritor)
admin.site.register(HeritageProject)
admin.site.register(Resource)
admin.site.register(Interaction)
