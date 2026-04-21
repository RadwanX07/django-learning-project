from django.shortcuts import render,redirect,get_object_or_404
from to_do.models import Task

# Create your views here.

def task_list(request):
    #Create
    if request.method == "POST":
        name = request.POST.get('name')
        if name:
            Task.objects.create(name=name)
        return redirect('task_list')
    tasks = Task.objects.all().order_by('-created_at')
    context = {'tasks': tasks}

    return render(request,'to_do.html',context)

def edit_task(request,pk):
    task = get_object_or_404(Task,id = pk)

    if request.method == "POST":
        new_name = request.POST.get('name')
        if new_name:
            task.name = new_name
            task.save()
        return redirect('task_list')
    return render(request, 'edit_task.html', {'task': task})


def delete_task(request,pk):
    task = Task.objects.get(id=pk)
    task.delete()
    return redirect('task_list')

def toggle_task(request,pk):
    task = get_object_or_404(Task,id=pk)

    if request.method == "POST":
        task.is_completed = not task.is_completed
        task.save()
    return redirect('task_list')

