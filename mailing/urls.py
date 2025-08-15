from django.urls import path
from . import views

urlpatterns = [
    path('statistics/', views.StatisticsView.as_view(), name='statistics'),
    path('mailing/', include('mailing.urls')),
]
