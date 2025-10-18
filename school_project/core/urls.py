from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add_student'),
    path('edit/<init:pk>/', views.edit_student, name='edit_student'),
    path('delete/<init:pk>/', views.delete_student, name='delete_student'),
]