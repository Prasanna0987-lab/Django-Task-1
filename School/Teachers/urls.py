from django.urls import path
from . import views

urlpatterns = [
    path('', views.teachers_view, name='teachers_view'),
]
