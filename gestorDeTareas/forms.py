from django import forms
from django.forms import ModelForm
from django.contrib.auth.models import User 



class RegistrarForm(ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
        ]
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = ""

    def save(self, commit=True):
        
       
        user = super().save(commit=False)
       
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()

        from userProfiles.models import UserProfiles
        UserProfiles.objects.create(user=user)
        return user
    


class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Usuario'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Contraseña'
        })
    )