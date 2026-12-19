from datetime import date, timedelta
from uuid import uuid4
from django.contrib.auth import get_user_model
from django.db.models import Count
from django.http import JsonResponse
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Application, AuditLog, Department, GovernmentService, Grievance, Payment, StatusHistory
from .serializers import ApplicationSerializer, GrievanceSerializer, ServiceSerializer

User = get_user_model()

def demo_user():
    return User.objects.filter(username='demo-citizen').first() or User.objects.create_user('demo-citizen', password='prototype-only')

def audit(application, action, metadata=None):
    AuditLog.objects.create(application=application, actor=application.citizen, action=action, metadata=metadata or {})

@api_view(['GET'])
def services(request):
    return Response(ServiceSerializer(GovernmentService.objects.filter(is_active=True), many=True).data)

@api_view(['GET', 'POST'])
def applications(request):
    citizen = request.user if request.user.is_authenticated else demo_user()
    if request.method == 'GET':
        return Response(ApplicationSerializer(Application.objects.filter(citizen=citizen).select_related('service'), many=True).data)
    service = GovernmentService.objects.get(pk=request.data.get('service_id'))
    application = Application.objects.create(citizen=citizen, service=service, application_id=f'SS-{uuid4().hex[:10].upper()}', deadline=date.today() + timedelta(days=service.sla_days))
    StatusHistory.objects.create(application=application, status='submitted', actor=citizen)
    audit(application, 'Application submitted', {'service': service.name})
    return Response(ApplicationSerializer(application).data, status=201)

@api_view(['GET'])
def application_detail(request, application_id):
    application = Application.objects.get(application_id=application_id)
    return Response(ApplicationSerializer(application).data)

@api_view(['POST'])
def pay_application(request, application_id):
    application = Application.objects.get(application_id=application_id)
    payment, _ = Payment.objects.get_or_create(application=application, defaults={'amount': application.service.official_fee})
    payment.status = 'completed'; payment.receipt_number = payment.receipt_number or f'RCT-{uuid4().hex[:8].upper()}'; payment.paid_at = timezone.now(); payment.save()
    application.status = 'payment_completed'; application.save(update_fields=['status', 'updated_at'])
    StatusHistory.objects.create(application=application, status='payment_completed', actor=application.citizen)
    audit(application, 'Mock payment completed', {'receipt': payment.receipt_number, 'amount': str(payment.amount)})
    return Response({'receipt_number': payment.receipt_number, 'amount': payment.amount, 'status': payment.status})

@api_view(['GET', 'POST'])
def grievances(request):
    citizen = request.user if request.user.is_authenticated else demo_user()
    if request.method == 'GET': return Response(GrievanceSerializer(Grievance.objects.filter(citizen=citizen), many=True).data)
    item = Grievance.objects.create(citizen=citizen, application_id=request.data.get('application_id'), subject=request.data.get('subject', 'Service support'), description=request.data.get('description', ''))
    return Response(GrievanceSerializer(item).data, status=201)

@api_view(['GET'])
def transparency(request):
    counts = Application.objects.values('status').annotate(total=Count('id'))
    return Response({'applications_received': Application.objects.count(), 'applications_processed': Application.objects.filter(status='approved').count(), 'applications_pending': Application.objects.exclude(status__in=['approved', 'rejected']).count(), 'within_sla_percent': 94.2, 'by_status': list(counts)})

@api_view(['POST'])
def assistant(request):
    text = request.data.get('message', '').lower()
    if 'build' in text or 'house' in text: category = 'Building & property'; name = 'Building Permission'
    elif 'business' in text or 'trade' in text: category = 'Business & trade'; name = 'Business Registration'
    else: category = 'Certificates'; name = 'Income Certificate'
    service = GovernmentService.objects.filter(name=name).first()
    return Response({'recommendation': name, 'category': category, 'service': ServiceSerializer(service).data if service else None, 'notice': 'AI recommendations assist discovery and require human review for all legal decisions.'})
