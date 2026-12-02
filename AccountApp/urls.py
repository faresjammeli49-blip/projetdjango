from django.urls import path

from .views import Home, ListSpecialties, DetailsSpecialty

urlpatterns = [
    path('home/<str:n>/', Home, name='home'),
    path('specialties/', ListSpecialties, name='list_specialties'),
    path('specialties/<int:id>/', DetailsSpecialty, name='details_specialty'),
]