from .models import Board , TaskList , Task
from django import forms


class addBoardForm(forms.ModelForm):

    class Meta:
        model = Board
        fields = ['name']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)  # recibimos el usuario
        super().__init__(*args, **kwargs)

    def save(self, commit=True):
        board = super().save(commit=False)
        
        # asignamos el owner
        board.owner = self.user

        if commit:
            board.save()

        return board
    
class addTaskListForm(forms.ModelForm):

    class Meta:
        model = TaskList
        fields = ['name']


class addTask(forms.ModelForm):

    class Meta:
        model = Task
        fields = ['title']