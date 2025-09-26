from django.urls import path
from . import views

app_name = 'doctors'

urlpatterns = [
    path('', views.doctors, name='doctors'),
    path('doctors.html', views.doctors, name='doctors'),
    path('doctors', views.doctors, name='doctors'),
]