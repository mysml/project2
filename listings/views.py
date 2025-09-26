from django.shortcuts import render

# from django.http import HttpResponse
#
# def index(request):
#    return HttpResponse("<h1>Hello World!!</h1>")


def listing(request):
    return render(request,'listings/listing.html')

def listings(request):
    return render(request,'listings/listings.html')

def search(request):
    return render(request,'listings/search.html')