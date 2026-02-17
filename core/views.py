from django.shortcuts import render
# from templates import home
from django.http import HttpResponse

# Create your views here.
def home(req):
    return HttpResponse("Hello World")