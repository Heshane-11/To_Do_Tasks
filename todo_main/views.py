from django.shortcuts import render
from input.models import Task
from django.utils import timezone

def home(request):
    priority_order = {'High': 1, 'Medium': 2, 'Low': 3}

    # 🔍 Get search query (if any)
    q = request.GET.get('q', '')

    # 🧮 Filter tasks
    tasks = Task.objects.filter(is_completed=False)
    if q:
        tasks = tasks.filter(task__icontains=q)

    # 🧩 Sort by priority (High → Medium → Low)
    task = sorted(tasks, key=lambda x: priority_order.get(x.priority, 4))

    # ✅ Completed tasks
    completed_tasks = Task.objects.filter(is_completed=True)

    # 📊 Progress bar logic
    total_tasks = Task.objects.count()
    completed_count = completed_tasks.count()
    completed_percent = int((completed_count / total_tasks) * 100) if total_tasks > 0 else 0

    # 📦 Send all data to template
    data = {
        'task': task,
        'completed_tasks': completed_tasks,
        'today': timezone.now(),
        'total_tasks': total_tasks,
        'completed_tasks_count': completed_count,
        'completed_percent': completed_percent,
        'query': q,  # pass query string directly to template
    }
    return render(request, 'home.html', data)
