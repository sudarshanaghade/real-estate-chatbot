from django.urls import path
from . import views

urlpatterns = [
    path('analyze/', views.analyze_real_estate, name='analyze_real_estate'),
]