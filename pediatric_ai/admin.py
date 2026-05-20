
from django.contrib import admin
from .models import Patient, Diagnosis

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['patient_id', 'age_months', 'weight_kg', 'muac_cm', 'created_at']
    list_filter = ['created_at', 'fever', 'cough']
    search_fields = ['patient_id']

@admin.register(Diagnosis)
class DiagnosisAdmin(admin.ModelAdmin):
    list_display = ['patient', 'primary_diagnosis', 'confidence_score', 'risk_level', 'created_at']
    list_filter = ['risk_level', 'sam_flag', 'created_at']
    readonly_fields = ['created_at']
