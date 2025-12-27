from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),  # Example additional route
    path('proyectos/', views.proyectos_list, name='proyectos_list'),  # New route for proyectos list
    path('crear_proyecto/', views.crear_proyecto, name='crear_proyecto'),  # New route for crear proyecto
] 