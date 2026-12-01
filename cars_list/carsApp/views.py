from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Cars

def hello(request):
    template = loader.get_template('myfirst.html')
    return HttpResponse(template.render())

def base(request):
    cars = Cars.objects.all()

    context = {
    'cars': cars
    }

    return render(request, 'cars.html', context)

def base2(request):
    cars = Cars.objects.all().values()
    template = loader.get_template('cars.html')

    context = {
    'cars': cars
    }

    return HttpResponse(template.render(context, request))