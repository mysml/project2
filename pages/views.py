from django.shortcuts import render

# from django.http import HttpResponse
#
# def index(request):
#    return HttpResponse("<h1>Hello World!!</h1>")


def index(request):
    return render(request,'pages/index.html')

def about(request):
    return render(request,'pages/about.html')

def listing(request):
    return render(request,'pages/listing.html')

def listings(request):
    return render(request,'pages/listings.html')