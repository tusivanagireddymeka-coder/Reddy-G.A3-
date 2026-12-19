from rest_framework import serializers
from .models import Application, GovernmentService, Grievance, Payment

class ServiceSerializer(serializers.ModelSerializer):
    department = serializers.CharField(source='department.name', read_only=True)
    class Meta:
        model = GovernmentService
        fields = ['id','name','category','description','official_fee','sla_days','department']

class ApplicationSerializer(serializers.ModelSerializer):
    service_name = serializers.CharField(source='service.name', read_only=True)
    history = serializers.SerializerMethodField()
    class Meta:
        model = Application
        fields = ['application_id','service_name','status','submitted_at','updated_at','deadline','history']
    def get_history(self, obj):
        return [{'status': item.status, 'reason': item.reason, 'created_at': item.created_at} for item in obj.history.order_by('created_at')]

class GrievanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grievance
        fields = ['id','application','subject','description','status','created_at']

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['amount','status','receipt_number','paid_at']
