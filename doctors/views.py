from django.shortcuts import render

# from django.http import HttpResponse
#
# def index(request):
#    return HttpResponse("<h1>Hello World!!</h1>")

def doctors(request):
    return render(request,'doctors/doctors.html')
