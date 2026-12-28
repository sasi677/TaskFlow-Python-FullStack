from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Project, Task
from .serializers import ProjectSerializer, TaskSerializer

class OwnedQuerysetMixin:
    permission_classes = [IsAuthenticated]

class ProjectViewSet(OwnedQuerysetMixin, viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class TaskViewSet(OwnedQuerysetMixin, viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    def get_queryset(self):
        return Task.objects.filter(project__owner=self.request.user).select_related('project')
    def perform_create(self, serializer):
        project = serializer.validated_data['project']
        if project.owner_id != self.request.user.id:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('You cannot add tasks to another user’s project.')
        serializer.save()
    def perform_update(self, serializer):
        project = serializer.validated_data.get('project', serializer.instance.project)
        if project.owner_id != self.request.user.id:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('You cannot move tasks to another user’s project.')
        serializer.save()
