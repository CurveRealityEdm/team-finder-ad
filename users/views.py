from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.core.paginator import Paginator
from django.http import Http404

from .models import CustomUser
from .forms import RegisterForm, LoginForm, EditProfileForm

PAGE_SIZE = 12


def paginate(queryset, request):
    paginator = Paginator(queryset, PAGE_SIZE)
    return paginator.get_page(request.GET.get('page'))


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('users:login')
    return render(request, 'users/register.html', {'form': form})


def user_login(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.cleaned_data['user'])
        return redirect('projects:project_list')
    return render(request, 'users/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('projects:project_list')


def user_detail(request, pk):
    profile_user = CustomUser.objects.filter(pk=pk).first()
    if profile_user is None:
        raise Http404
    return render(request, 'users/user-details.html', {'user': profile_user})


@login_required
def edit_profile(request):
    form = EditProfileForm(request.POST or None, request.FILES or None, instance=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('users:user_detail', pk=request.user.pk)
    return render(request, 'users/edit_profile.html', {'form': form})


@login_required
def change_password(request):
    form = PasswordChangeForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        return redirect('users:user_detail', pk=request.user.pk)
    return render(request, 'users/change_password.html', {'form': form})


def users_list(request):
    qs = CustomUser.objects.all()
    return render(request, 'users/participants.html', {'participants': paginate(qs, request)})
