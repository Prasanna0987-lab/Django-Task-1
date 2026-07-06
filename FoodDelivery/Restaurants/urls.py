from django.urls import path
from . import views

urlpatterns = [
    path('', views.restaurants_view, name='restaurants_view'),
]
