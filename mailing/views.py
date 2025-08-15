from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Client
from .forms import ClientForm
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView
from .models import Mailing, Attempt

@method_decorator(login_required, name='dispatch')
class StatisticsView(TemplateView):
    template_name = 'mailing/statistics.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user

        # Определяем, является ли пользователь менеджером
        is_manager = user.groups.filter(name='Менеджеры').exists()

        # Получаем рассылки: все (для менеджера) или только свои
        if is_manager:
            mailings = Mailing.objects.all()
        else:
            mailings = Mailing.objects.filter(owner=user)

        # Считаем попытки
        attempts = Attempt.objects.filter(mailing__in=mailings)
        successful = attempts.filter(status='success').count()
        failed = attempts.filter(status='failed').count()
        total_attempts = attempts.count()

        # Количество уникальных получателей
        unique_clients = sum(
            mailing.clients.count() for mailing in mailings
        )

        context.update({
            'total_attempts': total_attempts,
            'successful': successful,
            'failed': failed,
            'unique_clients': unique_clients,
            'is_manager': is_manager,
            'mailings_count': mailings.count(),
        })

        return context


class MailingListView(LoginRequiredMixin, ListView):
    model = Mailing


    def get_queryset(self):
        if self.request.user.groups.filter(name='Менеджеры').exists():
            return Mailing.objects.all()
        return Mailing.objects.filter(owner=self.request.user)

class ClientListView(LoginRequiredMixin, ListView):
    model = Client


    def get_queryset(self):
        if self.request.user.groups.filter(name='Менеджеры').exists():
            return Client.objects.all()
        return Client.objects.filter(owner=self.request.user)


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    success_url = reverse_lazy('client_list')


    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


    def statistics_view(request):
        if request.user.groups.filter(name='Менеджеры').exists():
            mailings = Mailing.objects.all()
        else:
            mailings = Mailing.objects.filter(owner=request.user)

        total_sent = Attempt.objects.filter(mailing__in=mailings).count()
        successful = Attempt.objects.filter(mailing__in=mailings, status='success').count()
        failed = Attempt.objects.filter(mailing__in=mailings, status='failed').count()

        context = {
            'total_sent': total_sent,
            'successful': successful,
            'failed': failed,
            'mailings': mailings,
        }
        return render(request, 'mailing/statistics.html', context)

