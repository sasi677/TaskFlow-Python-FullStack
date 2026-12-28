from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api import ProjectViewSet, TaskViewSet

router = DefaultRouter()
router.register('projects', ProjectViewSet, basename='api-project')
router.register('tasks', TaskViewSet, basename='api-task')

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('projects/new/', views.project_create, name='project_create'),
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
    path('projects/<int:pk>/delete/', views.project_delete, name='project_delete'),
    path('projects/<int:project_id>/tasks/new/', views.task_create, name='task_create'),
    path('tasks/new/', views.task_create, name='task_create_general'),
    path('tasks/<int:pk>/edit/', views.task_edit, name='task_edit'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),
    path('tasks/<int:pk>/status/', views.task_status, name='task_status'),
    path('api/', include(router.urls)),
]
