from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

# def members(request):
#     return HttpResponse("This thing is working")
def members(request):
    template = loader.get_template('model.html')
    return HttpResponse(template.render())
