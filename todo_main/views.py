from django.http import HttpResponse
from django.shortcuts import render
from input.models import Task

def home(request):
    priority_order = {'High': 1, 'Medium': 2, 'Low': 3}

    task = sorted(
        Task.objects.filter(is_completed=False),
        key=lambda x: priority_order.get(x.priority, 4)
    )

    completed_tasks = Task.objects.filter(is_completed=True)

    data = {
        'task' : task,
        'completed_tasks' : completed_tasks
    }
    return render(request, 'home.html', data)