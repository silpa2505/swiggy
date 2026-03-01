from django.shortcuts import render

# Create your views here
from django.http import HttpResponse
def biriyani(request):
    return HttpResponse('<h1>is my favourite food </h1>')
