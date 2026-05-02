# core/management/commands/create_missing_profiles.py
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Profile

class Command(BaseCommand):
    help = 'Creates missing Profile objects for all Users'

    def handle(self, *args, **kwargs):
        users = User.objects.all()
        count = 0
        for user in users:
            try:
                profile = user.profile
            except Profile.DoesNotExist:
                Profile.objects.create(user=user)
                count += 1
        self.stdout.write(self.style.SUCCESS(f'Created {count} missing profiles'))