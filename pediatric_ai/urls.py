
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('analyze/', views.analyze_patient, name='analyze'),
    path('stats/', views.get_stats, name='stats'),
    path('demo/', views.generate_demo_patient, name='demo'),

    # Emergency alerts
    path('emergency/trigger/', views.trigger_emergency, name='emergency_trigger'),
    path('emergency/feed/', views.emergency_feed, name='emergency_feed'),
]

