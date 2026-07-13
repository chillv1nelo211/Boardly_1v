from django.contrib import admin
from .models import Board , TaskList , Task
# Register your models here.
@admin.register(Board)
class Board(admin.ModelAdmin):
    list_display = [
         'name','owner','created_at'
    ]

    list_filter = ["owner"]
    search_fields = ["owner"]

@admin.register(TaskList)
class TaskList(admin.ModelAdmin):
    list_display = [
         'name','board'
    ]

    list_filter = ["name","board"]
    search_fields = ["name"]

@admin.register(Task)
class Task(admin.ModelAdmin):
    list_display = [
         'title','task_list','created_at'
    ]

    list_filter = ["title","created_at"]
    search_fields = ["title"]