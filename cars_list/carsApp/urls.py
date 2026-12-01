from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello, name='hello'),
    path('', views.base, name='base'),
    path('base2/', views.base2, name='base2'),
]