from django.urls import path
from . import views

app_name = 'listings'

urlpatterns = [
    path('', views.listings, name='listings'),
    path('<int:listing_id>', views.listing, name='listing'),
    path('search', views.search, name='search'),

    # path('', views.listings, name='listings'),
    # path('listings.html', views.listings, name='listings'),
    # path('listing.html', views.listing, name='listing'),
    # path('listing', views.listing, name='listing'),
    # path('<int:listing_id>', views.listing, name='listing'),
    # path('search.html', views.search, name='search'),
    # path('search', views.search, name='search'),
]