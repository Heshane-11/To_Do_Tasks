from django.http import HttpResponse
from django.shortcuts import render
from input.models import Task

def home(request):
    task = Task.objects.filter(is_completed = False)
    data = {
        'task' : task,
    }
    return render(request, 'home.html', data)