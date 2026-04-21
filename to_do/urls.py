from django.contrib import admin
from django.urls import path
from .views import task_list,delete_task,toggle_task,edit_task

urlpatterns = [
    path('',task_list,name='task_list'),
    path('delete/<int:pk>/',delete_task,name="delete_task"),
    path('toggle/<int:pk>/',toggle_task,name="toggle_task"),
    path('edit/<int:pk>/', edit_task, name='edit_task')
]
