from django.urls import path
from . import views

app_name = 'farm'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('irrigation/', views.irrigation_management, name='irrigation'),
    path('observer/', views.plant_observer, name='observer'),
    path('irrigation/toggle-valve/<int:plot_id>/', views.toggle_valve, name='toggle_valve'),
    path('irrigation/set-auto/<int:plot_id>/', views.set_auto_mode, name='set_auto_mode'),
    path('irrigation/toggle-motor/', views.toggle_motor, name='toggle_motor'),
]

