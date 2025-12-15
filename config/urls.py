from django.contrib import admin
from django.urls import path
from todo.views import todo_list, add_todo

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', todo_list),
    path('add/', add_todo),
]
