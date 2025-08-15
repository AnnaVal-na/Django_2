from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from mailing.models import Mailing, Client, Message


class Command(BaseCommand):
    help = 'Создает группу Менеджеры и назначает права'

    def handle(self, *args, **options):
        manager_group, created = Group.objects.get_or_create(name='Менеджеры')

        # Добавляем права на просмотр всех рассылок
        ct_mailing = ContentType.objects.get_for_model(Mailing)
        perm_view_all = Permission.objects.get_or_create(
            codename='can_view_all_mailings',
            name='Может просматривать все рассылки',
            content_type=ct_mailing
        )[0]
        manager_group.permissions.add(perm_view_all)

        # Добавляем права на отключение рассылок
        perm_disable = Permission.objects.get_or_create(
            codename='can_disable_mailings',
            name='Может отключать рассылки',
            content_type=ct_mailing
        )[0]
        manager_group.permissions.add(perm_disable)

        # Права на клиентов
        ct_client = ContentType.objects.get_for_model(Client)
        for perm in ['view_client', 'view_message']:
            permission = Permission.objects.get(codename=perm, content_type=ct_client)
            manager_group.permissions.add(permission)

        self.stdout.write(self.style.SUCCESS('Группа "Менеджеры" создана и права назначены'))
