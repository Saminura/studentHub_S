from django.urls import path
from .views import grades_list

urlpatterns = [
    path('', grades_list, name='grades_list'),
]
