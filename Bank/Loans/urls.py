from django.urls import path
from . import views

urlpatterns = [
    path('', views.loans_view, name='loans_view'),
]
