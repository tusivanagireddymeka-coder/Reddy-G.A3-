from django.contrib import admin
from .models import AuditLog, Department, Document, GovernmentService, Application, Grievance, Payment, StatusHistory

admin.site.register([AuditLog, Department, Document, GovernmentService, Application, Grievance, Payment, StatusHistory])
