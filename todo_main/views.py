from django.http import HttpResponse
from django.shortcuts import render
from input.models import Task

def home(request):
    task = Task.objects.filter(is_completed = False)
    completed_tasks = Task.objects.filter(is_completed = True)
    data = {
        'task' : task,
        'completed_tasks' : completed_tasks
    }
    return render(request, 'home.html', data)