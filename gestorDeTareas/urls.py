"""
URL configuration for gestorDeTareas project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from .views import LoginView , RegisterView , LogoutView
from board.views import BoardCreateView , BoardDetailView , TaskDeleteView , TaskUpdateView , BoardDataAPIView , TelegramTokenLookupAPIView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',LoginView.as_view(),name="login"),
    path('register/',RegisterView.as_view(),name="register"),
    path('logout',LogoutView,name='logout' ),
    path('board/',BoardCreateView.as_view(),name="board"),
    path('board/<int:pk>',BoardDetailView.as_view(),name="board_detail"),
    path('task/<int:pk>/delete/', TaskDeleteView.as_view(), name='task_delete'),
    path('task/update/<int:pk>', TaskUpdateView.as_view(), name = 'taskUpdate'),
    path('api/board-tasks/', BoardDataAPIView.as_view(), name='api_board_tasks'),
    path('api/telegram/', TelegramTokenLookupAPIView.as_view(), name='api_telegram_tasks'),
]+  static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
