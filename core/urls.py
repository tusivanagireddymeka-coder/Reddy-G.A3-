from django.urls import path
from . import views

urlpatterns = [
    path('services/', views.services), path('applications/', views.applications),
    path('applications/<str:application_id>/', views.application_detail),
    path('applications/<str:application_id>/pay/', views.pay_application),
    path('grievances/', views.grievances), path('assistant/', views.assistant),
    path('transparency/', views.transparency),
]
