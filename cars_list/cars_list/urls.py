from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('carsApp.urls')),
    path('admin/', admin.site.urls),
]
