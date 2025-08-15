from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmiewV
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import UserRegisterForm, UserProfileForm, CustomPasswordResetForm
from .models import User


def index(request):
    total_mailings = 0
    active_mailings = 0
    unique_clients = 0

    context = {
        'total_mailings': total_mailings,
        'active_mailings': active_mailings,
        'unique_clients': unique_clients,
    }
    return render(request, 'index.html', context)


class RegisterView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect('index')


def login_view(request):

    pass


def logout_view(request):
    logout(request)
    return redirect('index')


class ProfileView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserProfileForm
    success_url = reverse_lazy('profile')
    template_name = 'users/profile.html'

    def get_object(self, queryset=None):
        return self.request.user


class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm
    template_name = 'users/password_reset.html'
    email_template_name = 'users/password_reset_email.html'
    success_url = reverse_lazy('password_reset_done')

from django.core.cache import cache

def index(request):
    total_mailings = cache.get('total_mailings')
    if not total_mailings:
        total_mailings = Mailing.objects.count()
        cache.set('total_mailings', total_mailings, 60 * 15)  # 15 минут

    active_mailings = cache.get('active_mailings')
    if not active_mailings:
        active_mailings = Mailing.objects.filter(status='running').count()
        cache.set('active_mailings', active_mailings, 60 * 15)

    unique_clients = cache.get('unique_clients')
    if not unique_clients:
        unique_clients = Client.objects.values('email').distinct().count()
        cache.set('unique_clients', unique_clients, 60 * 15)

    context = {
        'total_mailings': total_mailings,
        'active_mailings': active_mailings,
        'unique_clients': unique_clients,
    }
    return render(request, 'index.html', context)
