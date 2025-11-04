
from django.http import HttpResponseRedirect
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('heritage.urls')),
path('', lambda request: HttpResponseRedirect('http://localhost:5173/')),
]
