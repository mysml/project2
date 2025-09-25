from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.index, name='index'),
    path('index.html', views.index, name='index'),
    path('about', views.about, name='about'),
    path('about.html', views.about, name='about'),
    path('listings', views.listings, name='listings'),
    path('listings.html', views.listings, name='listings'),
    path('listing', views.listing, name='listing'),
    path('listing.html', views.listing, name='listing'),
]