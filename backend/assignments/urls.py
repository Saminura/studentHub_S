
from django.urls import path
from . import views

urlpatterns = [
    path('', views.assignment_list, name='assignment_list'),
    path('submit/', views.submit_assignment, name='submit_assignment'),
]
