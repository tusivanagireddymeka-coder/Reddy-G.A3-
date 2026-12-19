from django.conf import settings
from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=120)
    code = models.CharField(max_length=20, unique=True)
    def __str__(self): return self.name

class GovernmentService(models.Model):
    name = models.CharField(max_length=160)
    category = models.CharField(max_length=80)
    description = models.TextField()
    official_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    sla_days = models.PositiveIntegerField(default=30)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='services')
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.name

class Application(models.Model):
    STATUS_CHOICES = [('submitted','Submitted'),('documents_verified','Documents verified'),('payment_completed','Payment completed'),('department_assigned','Department assigned'),('officer_review','Officer review'),('inspection','Inspection'),('approved','Approved'),('returned','Returned'),('rejected','Rejected')]
    citizen = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    service = models.ForeignKey(GovernmentService, on_delete=models.PROTECT, related_name='applications')
    application_id = models.CharField(max_length=32, unique=True)
    status = models.CharField(max_length=40, choices=STATUS_CHOICES, default='submitted')
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deadline = models.DateField(null=True, blank=True)
    def __str__(self): return self.application_id

class StatusHistory(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='history')
    status = models.CharField(max_length=40)
    reason = models.TextField(blank=True)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)

class Document(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='documents')
    name = models.CharField(max_length=120)
    file = models.FileField(upload_to='documents/', blank=True)
    verified = models.BooleanField(default=False)
    verification_note = models.CharField(max_length=255, blank=True)

class Payment(models.Model):
    application = models.OneToOneField(Application, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='pending')
    receipt_number = models.CharField(max_length=40, unique=True, null=True, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)

class Grievance(models.Model):
    application = models.ForeignKey(Application, null=True, blank=True, on_delete=models.SET_NULL)
    citizen = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    subject = models.CharField(max_length=160)
    description = models.TextField()
    status = models.CharField(max_length=30, default='open')
    created_at = models.DateTimeField(auto_now_add=True)

class AuditLog(models.Model):
    application = models.ForeignKey(Application, null=True, blank=True, on_delete=models.SET_NULL)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=120)
    metadata = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
