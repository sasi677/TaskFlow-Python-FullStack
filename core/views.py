from django.contrib import messages
from django import forms
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProjectForm, TaskForm
from .models import Project, Task

@login_required
def dashboard(request):
    projects = Project.objects.filter(owner=request.user).prefetch_related('tasks')
    tasks = Task.objects.filter(project__owner=request.user)
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '')
    if query:
        tasks = tasks.filter(Q(title__icontains=query) | Q(description__icontains=query) | Q(project__name__icontains=query))
    if status in dict(Task.Status.choices):
        tasks = tasks.filter(status=status)
    context = {
        'projects': projects, 'tasks': tasks[:30], 'query': query, 'selected_status': status,
        'total': Task.objects.filter(project__owner=request.user).count(),
        'completed': Task.objects.filter(project__owner=request.user, status=Task.Status.DONE).count(),
        'in_progress': Task.objects.filter(project__owner=request.user, status=Task.Status.IN_PROGRESS).count(),
        'todo': Task.objects.filter(project__owner=request.user, status=Task.Status.TODO).count(),
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def project_create(request):
    form = ProjectForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        project = form.save(commit=False); project.owner = request.user; project.save()
        messages.success(request, 'Project created successfully.'); return redirect('dashboard')
    return render(request, 'core/form.html', {'form': form, 'heading': 'Create a project', 'back_url': 'dashboard'})

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)
    tasks = project.tasks.all()
    return render(request, 'core/project_detail.html', {'project': project, 'tasks': tasks})

@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)
    if request.method == 'POST':
        project.delete(); messages.success(request, 'Project deleted.'); return redirect('dashboard')
    return render(request, 'core/confirm_delete.html', {'object': project, 'back_url': 'dashboard'})

@login_required
def task_create(request, project_id=None):
    project = get_object_or_404(Project, pk=project_id, owner=request.user) if project_id else None
    form = TaskForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        if project: task.project = project
        else:
            project_id_post = request.POST.get('project')
            task.project = get_object_or_404(Project, pk=project_id_post, owner=request.user)
        task.save(); messages.success(request, 'Task added successfully.')
        return redirect('project_detail', pk=task.project_id)
    if not project:
        form.fields['project'] = forms.ModelChoiceField(queryset=Project.objects.filter(owner=request.user), required=True)
    return render(request, 'core/form.html', {'form': form, 'heading': 'Add a task', 'back_url': 'project_detail' if project else 'dashboard', 'back_pk': project.pk if project else None})

@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk, project__owner=request.user)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == 'POST' and form.is_valid():
        form.save(); messages.success(request, 'Task updated.'); return redirect('project_detail', pk=task.project_id)
    return render(request, 'core/form.html', {'form': form, 'heading': 'Edit task', 'back_url': 'project_detail', 'back_pk': task.project_id})

@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, project__owner=request.user); project_id = task.project_id
    if request.method == 'POST':
        task.delete(); messages.success(request, 'Task deleted.'); return redirect('project_detail', pk=project_id)
    return render(request, 'core/confirm_delete.html', {'object': task, 'back_url': 'project_detail', 'back_pk': project_id})

@login_required
def task_status(request, pk):
    task = get_object_or_404(Task, pk=pk, project__owner=request.user)
    if request.method == 'POST':
        next_status = request.POST.get('status')
        if next_status in dict(Task.Status.choices):
            task.status = next_status; task.save(update_fields=['status', 'updated_at'])
            messages.success(request, 'Task status updated.')
    return redirect(request.POST.get('next') or 'dashboard')
