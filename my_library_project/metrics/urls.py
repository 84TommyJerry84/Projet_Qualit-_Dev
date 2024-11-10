# metrics/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.metrics_view, name='metrics'),
]
