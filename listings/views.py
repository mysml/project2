from django.shortcuts import render
from .models import Listing
# from django.http import HttpResponse
#
# def index(request):
#    return HttpResponse("<h1>Hello World!!</h1>")

def listings(request):
    listings = Listing.objects.all()
    context = {"listings":listings}
    return render(request,'listings/listings.html',context)

def listing(request):
    return render(request,'listings/listing.html')

def search(request):
    return render(request,'listings/search.html')