from django.shortcuts import render, redirect
from .models import Todo

def todo_list(request):
    todos = Todo.objects.all()
    return render(request, 'todo/list.html', {'todos': todos})

def add_todo(request):
    if request.method == 'POST':
        Todo.objects.create(title=request.POST['title'])
    return redirect('/')
