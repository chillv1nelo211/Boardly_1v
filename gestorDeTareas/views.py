
from django.contrib.auth import login , logout , authenticate
from django.views.generic import CreateView , DetailView , UpdateView , ListView,DeleteView
from django.contrib import messages
from django.views.generic.edit import FormView
from .forms import LoginForm , RegistrarForm
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy , reverse
from django.contrib.auth.models import User
from django.shortcuts import redirect

class LoginView(FormView):
    template_name = 'core/login.html'
    form_class = LoginForm

    def form_valid(self, form):
        usuario = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password')
        user = authenticate(username=usuario, password=password)

        if user is not None:  
            login(self.request, user)
            messages.success(self.request,(f"Bienvenido de nuevo {user.username}"))
            return HttpResponseRedirect('board/')
            
        
        else:
            messages.add_message(self.request ,messages.ERROR, "Usario no valido o contraseña no valida" )
            return super().form_invalid(form)



class RegisterView(CreateView):
    model = User
    template_name = 'core/register.html'
    success_url = reverse_lazy('login')
    form_class = RegistrarForm
    
    
    def form_valid(self, form):
        messages.success(self.request,("Usuario registrado satisfactoriamente"))
        return super().form_valid(form)
    
def LogoutView(request):
    logout(request)
    messages.add_message(request ,messages.INFO, "Has cerrado sesion satisfactoriamente " )
    return redirect('login')