import json
from http import HTTPStatus

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, Http404
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST

from .models import Project, Skill, STATUS_CLOSED
from .forms import ProjectForm

PAGE_SIZE = 12
SKILLS_SEARCH_LIMIT = 10


def paginate(queryset, request):
    paginator = Paginator(queryset, PAGE_SIZE)
    return paginator.get_page(request.GET.get('page'))


def project_list(request):
    all_skills = Skill.objects.order_by('name')
    active_skill = request.GET.get('skill', '')
    projects = Project.objects.select_related('owner').prefetch_related('participants', 'skills')
    if active_skill:
        projects = projects.filter(skills__name=active_skill)
    return render(request, 'projects/project_list.html', {
        'projects': paginate(projects, request),
        'all_skills': [s.name for s in all_skills],
        'active_skill': active_skill,
    })


def project_detail(request, pk):
    project = (
        Project.objects.select_related('owner').prefetch_related('participants', 'skills')
        .filter(pk=pk).first()
    )
    if project is None:
        raise Http404
    return render(request, 'projects/project-details.html', {'project': project})


@login_required
def create_project(request):
    form = ProjectForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        project = form.save(commit=False)
        project.owner = request.user
        project.save()
        return redirect('projects:project_detail', pk=project.pk)
    return render(request, 'projects/create-project.html', {'form': form, 'is_edit': False})


@login_required
def edit_project(request, pk):
    project = Project.objects.filter(pk=pk, owner=request.user).first()
    if project is None:
        raise Http404
    form = ProjectForm(request.POST or None, instance=project)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('projects:project_detail', pk=project.pk)
    return render(request, 'projects/create-project.html', {'form': form, 'is_edit': True})


@login_required
@require_POST
def complete_project(request, pk):
    project = Project.objects.filter(pk=pk, owner=request.user).first()
    if project is None:
        return JsonResponse({'error': 'not found'}, status=HTTPStatus.NOT_FOUND)
    project.status = STATUS_CLOSED
    project.save()
    return JsonResponse({'status': 'ok'})


@login_required
@require_POST
def toggle_participate(request, pk):
    project = Project.objects.filter(pk=pk).first()
    if project is None:
        return JsonResponse({'error': 'not found'}, status=HTTPStatus.NOT_FOUND)
    user = request.user
    if user == project.owner:
        return JsonResponse(
            {'status': 'error', 'message': 'Автор не может быть участником'},
            status=HTTPStatus.FORBIDDEN,
        )
    is_participant = project.participants.filter(id=user.id).exists()
    if is_participant:
        project.participants.remove(user)
    else:
        project.participants.add(user)
    return JsonResponse({'status': 'ok', 'participant': not is_participant})


def skills_search(request):
    query = request.GET.get('q', '').strip()
    skills = Skill.objects.filter(name__icontains=query)[:SKILLS_SEARCH_LIMIT]
    return JsonResponse([{'id': s.id, 'name': s.name} for s in skills], safe=False)


@login_required
@require_POST
def add_skill(request, pk):
    project = Project.objects.filter(pk=pk, owner=request.user).first()
    if project is None:
        return JsonResponse({'error': 'not found'}, status=HTTPStatus.NOT_FOUND)
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, ValueError):
        return JsonResponse({'error': 'invalid json'}, status=HTTPStatus.BAD_REQUEST)
    skill_id = data.get('skill_id')
    name = data.get('name', '').strip()
    if skill_id:
        skill = Skill.objects.filter(pk=skill_id).first()
        if skill is None:
            return JsonResponse({'error': 'skill not found'}, status=HTTPStatus.NOT_FOUND)
    elif name:
        skill, _ = Skill.objects.get_or_create(name=name)
    else:
        return JsonResponse({'error': 'no skill provided'}, status=HTTPStatus.BAD_REQUEST)
    project.skills.add(skill)
    return JsonResponse({'id': skill.id, 'name': skill.name})


@login_required
@require_POST
def remove_skill(request, pk, skill_id):
    project = Project.objects.filter(pk=pk, owner=request.user).first()
    if project is None:
        return JsonResponse({'error': 'not found'}, status=HTTPStatus.NOT_FOUND)
    skill = Skill.objects.filter(pk=skill_id).first()
    if skill is None:
        return JsonResponse({'error': 'skill not found'}, status=HTTPStatus.NOT_FOUND)
    project.skills.remove(skill)
    return JsonResponse({'status': 'ok'})
