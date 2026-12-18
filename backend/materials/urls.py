from django.urls import path
from .views import materials_list

urlpatterns = [
    path('', materials_list, name='materials_list'),
]
