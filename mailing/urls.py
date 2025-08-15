from django.urls import path
from . import views

urlpatterns = [
    path('statistics/', views.StatisticsView.as_view(), name='statistics'),
    path('clients/', views.ClientListView.as_view(), name='client_list'),
    path('clients/create/', views.ClientCreateView.as_view(), name='client_create'),
    path('mailings/', views.MailingListView.as_view(), name='mailing_list'),
]