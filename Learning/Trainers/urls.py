from django.urls import path
from . import views

urlpatterns = [
    path('', views.trainers_view, name='trainers_view'),
]
