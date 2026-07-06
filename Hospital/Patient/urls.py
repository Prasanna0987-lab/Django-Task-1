from django.urls import path
from . import views

urlpatterns = [
    path('', views.patient_view, name='patient_view'),
]
