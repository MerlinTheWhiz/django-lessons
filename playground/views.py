from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def say_hello(request):
    # In real scenario, we can ...
    # Pull data from db
    # Transform
    # Send email

    # return HttpResponse('Hello World')

    return render(request, 'hello.html', {'name': 'Merlin'})