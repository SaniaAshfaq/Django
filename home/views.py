from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def home(request):
    return HttpResponse("Hello, Django!")

def service(request):
    list = [{'Name': 'Web Development', 'Price': 1000},
            {'Name': 'App Development', 'Price': 2000},]
    context = {'services': list}
    return render(request, 'service.html', context)

def about(request):
    aboutdata = [{'Name': 'John Doe', 'Age': 30},
                 {'Name': 'Jane Smith', 'Age': 25},]
    context = {'about': aboutdata}
    return render(request, 'about.html', context)