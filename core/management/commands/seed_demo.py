from django.core.management.base import BaseCommand
from core.models import Department, GovernmentService, Application, StatusHistory
from django.contrib.auth import get_user_model
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Load safe mock services and a demo citizen account.'
    def handle(self, *args, **options):
        department, _ = Department.objects.get_or_create(code='UDD', defaults={'name': 'Urban Development Department'})
        services = [
            ('Building Permission', 'Building & property', 'Apply for a building permission with transparent review stages.', 2500, 30),
            ('Income Certificate', 'Certificates', 'Request an income certificate for eligible public services.', 50, 21),
            ('Residence Certificate', 'Certificates', 'Request proof of residence from the district office.', 30, 15),
            ('Business Registration', 'Business & trade', 'Register a new local business with the municipal department.', 1200, 20),
            ('Water Connection', 'Utilities', 'Apply for a new domestic water connection.', 500, 30),
        ]
        for name, category, description, fee, sla in services:
            GovernmentService.objects.update_or_create(name=name, defaults={'category': category, 'description': description, 'official_fee': fee, 'sla_days': sla, 'department': department})
        user, created = get_user_model().objects.get_or_create(username='demo-citizen', defaults={'first_name': 'Riya', 'last_name': 'Kapoor', 'email': 'demo@example.test'})
        if created: user.set_password('prototype-only'); user.save()
        service = GovernmentService.objects.get(name='Building Permission')
        application, created = Application.objects.get_or_create(application_id='SS-BP-2026-00481', defaults={'citizen': user, 'service': service, 'status': 'officer_review', 'deadline': date.today() + timedelta(days=26)})
        if created:
            for status in ['submitted', 'documents_verified', 'payment_completed', 'department_assigned', 'officer_review']:
                StatusHistory.objects.create(application=application, status=status, actor=user)
        self.stdout.write(self.style.SUCCESS('Demo data loaded.'))
