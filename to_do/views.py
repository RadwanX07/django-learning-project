from django.shortcuts import render,redirect,get_object_or_404
from to_do.models import Task
from .forms import TaskForm

# Create your views here.

def task_list(request):
    #Create
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()

            return redirect('task_list')
    
    tasks = Task.objects.all().order_by('-created_at')
    form = TaskForm()
    context = {'tasks':tasks , 'form': form}

    return render(request,'to_do.html',context)

def edit_task(request,pk):
    task = get_object_or_404(Task,id = pk)

    form = TaskForm(request.POST or None,instance=task)
    if form.is_valid():
        form.save()
        return redirect('task_list')
    return render(request, 'edit_task.html', {'form': form})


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

