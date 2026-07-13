from django.shortcuts import render
from .models import Board , TaskList , Task
from userProfiles.models import UserProfiles
from django.views.generic import CreateView , DetailView , UpdateView , ListView , DeleteView
from django.contrib import messages
from django.urls import reverse_lazy , reverse 
from .forms import addBoardForm , addTaskListForm , addTask
from django.shortcuts import redirect
from django.http import JsonResponse
from django.db.models import Q
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from rest_framework.authtoken.models import Token
import json
# Create your views here.


class BoardCreateView(CreateView):
    model = Board
    template_name = 'board/postBoard_create.html'
  
    success_url = reverse_lazy('board')
    form_class = addBoardForm
    context_object_name = 'board'
    

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user 
        return kwargs 
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['boards'] = Board.objects.filter(owner=self.request.user)  
        token_obj, _ = Token.objects.get_or_create(user=self.request.user)
        context['user_token_django'] = token_obj.key
        return context
    
    def form_valid(self, form):
        messages.success(self.request,("Tablero creado"))
        return super().form_valid(form)
    



class BoardDetailView(DetailView):
    model = Board
    template_name = 'board/board_detail.html'
    context_object_name = 'board'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = addTaskListForm()
        context['form2'] = addTask()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

    
        if 'name' in request.POST:
            form = addTaskListForm(request.POST)
            if form.is_valid():
                form.instance.board = self.object
                form.save()

        elif 'title' in request.POST:
            form2 = addTask(request.POST)

            if form2.is_valid():
                list_id = request.POST.get('list_id')
                task_list = TaskList.objects.get(id=list_id)

                form2.instance.task_list = task_list
                form2.save()

        return redirect('board_detail', pk=self.object.pk)
    




class TaskDeleteView(DeleteView):
    model = Task
    

    def get(self, *args, **kwargs):
        return redirect('board_detail', pk=self.get_object().task_list.board.pk)

    def delete(self, request, *args, **kwargs):

        self.object = self.get_object()
        
        
        board_pk = self.object.task_list.board.pk
        
      
        self.object.delete()
        
     
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
           
            return JsonResponse({}, status=204)
            
    
        return redirect('board_detail', pk=board_pk)

   
    def get_success_url(self):
        return reverse_lazy('board_detail', kwargs={'pk': self.object.task_list.board.pk})
    


class TaskUpdateView(UpdateView):
    model = Task
    template_name = "task/task_update.html"
    form_class = addTask

    def get_success_url(self):
        return reverse_lazy('board_detail', kwargs={'pk': self.object.task_list.board.pk})


@method_decorator(csrf_exempt, name='dispatch')
class TelegramTokenLookupAPIView(View):
    
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            telegram_id_recibido = data.get("telegram_id")
            
            if not telegram_id_recibido:
                return JsonResponse({'error': 'Falta el parámetro "telegram_id".'}, status=400)
            
           
            perfil = UserProfiles.objects.get(telegram_id=str(telegram_id_recibido).strip())
            
            
            token, _ = Token.objects.get_or_create(user=perfil.user)
            
            
            return JsonResponse({'user_token': token.key}, status=200)
            
        except UserProfiles.DoesNotExist:
            return JsonResponse({
                'error': 'El ID de Telegram no está vinculado a ningún usuario en el sistema.'
            }, status=404)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido.'}, status=400)
        except Exception as e:
            return JsonResponse({'error': f'Error interno: {str(e)}'}, status=500)
        
    
@method_decorator(csrf_exempt, name='dispatch')
class BoardDataAPIView(View):
    def get(self, request, *args, **kwargs):
        
        auth_header = request.headers.get('Authorization', '')
        
        if not auth_header or not auth_header.startswith('Token '):
            return JsonResponse({
                'error': 'No estas autorizado para ver este contenido'
            }, status=401)
            
        
        token_key = auth_header.split(' ')[1]
        
        try:
            
            token_obj = Token.objects.get(key=token_key)
            usuario_autenticado = token_obj.user 
        except Token.DoesNotExist:
            return JsonResponse({
                'error': 'El token proporcionado no es válido o ha expirado.'
            }, status=401)

        
        nombre_tablero = request.GET.get('name', '')
        if not nombre_tablero:
            return JsonResponse({
                'error': 'Falta el parámetro "name" en la consulta.'
            }, status=400)
            
        try:
            
            board = Board.objects.filter(
                Q(owner=usuario_autenticado) | Q(members=usuario_autenticado),
                name__icontains=nombre_tablero.strip()
            ).distinct().first()
            
            if not board:
                return JsonResponse({
                    'error': f'No se encontró ningún tablero con el nombre "{nombre_tablero}" para este usuario.'
                }, status=404)
                
            payload = {
                "tablero": board.name,
                "listas": []
            }
            
            
            for task_list in board.lists.all():
                list_data = {
                    "lista": task_list.name,
                    "tareas": [task.title for task in task_list.tasks.all()]
                }
                payload["listas"].append(list_data)
                
            return JsonResponse(payload, status=200, json_dumps_params={'ensure_ascii': False})
            
        except Exception as e:
            return JsonResponse({
                'error': f'Error interno en el servidor: {str(e)}'
            }, status=500)