from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Board(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='owned_boards'
    )
    
    members = models.ManyToManyField(
        User,
        related_name='boards',
        blank=True
    )
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    


class TaskList(models.Model):
    name = models.CharField(max_length=255)

    board = models.ForeignKey(
        Board,
        on_delete=models.CASCADE,
        related_name='lists'
    )
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name
    

class Task(models.Model):
    title = models.CharField(max_length=255) 
    description = models.TextField(blank=True)

    task_list = models.ForeignKey(
        TaskList,
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    assigned_to = models.ManyToManyField(
        User,
        related_name='tasks',
        blank=True
    )

    priority = models.CharField(
        max_length=10,
        choices=[
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High'),
        ],
        default='medium'
    )

    due_date = models.DateTimeField(null=True, blank=True)

    order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

