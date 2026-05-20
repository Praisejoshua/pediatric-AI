
from django.db import models
from django.utils import timezone

class Patient(models.Model):
    patient_id = models.CharField(max_length=20, unique=True)
    age_months = models.PositiveIntegerField()
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2)
    muac_cm = models.DecimalField(max_digits=4, decimal_places=2, help_text="Mid-Upper Arm Circumference")
    created_at = models.DateTimeField(default=timezone.now)

    # Symptoms (core)
    cough = models.BooleanField(default=False)
    fever = models.BooleanField(default=False)
    diarrhea = models.BooleanField(default=False)
    vomiting = models.BooleanField(default=False)
    lethargy = models.BooleanField(default=False)
    wheezing = models.BooleanField(default=False)
    skin_rash = models.BooleanField(default=False)
    poor_feeding = models.BooleanField(default=False)

    # Extended symptoms (added by 0004_expand_symptoms)
    runny_nose = models.BooleanField(default=False)
    sneezing = models.BooleanField(default=False)
    sore_throat = models.BooleanField(default=False)
    rash_or_skin_spots = models.BooleanField(default=False)
    stomach_pain = models.BooleanField(default=False)
    loss_of_appetite = models.BooleanField(default=False)
    fatigue_or_weakness = models.BooleanField(default=False)
    difficulty_breathing = models.BooleanField(default=False)
    swollen_glands = models.BooleanField(default=False)
    headache = models.BooleanField(default=False)
    red_or_watery_eyes = models.BooleanField(default=False)
    ear_pain = models.BooleanField(default=False)
    joint_pain = models.BooleanField(default=False)
    chills = models.BooleanField(default=False)
    excessive_crying_or_irritability = models.BooleanField(default=False)
    dehydration = models.BooleanField(default=False)
    high_temperature = models.BooleanField(default=False)
    body_aches = models.BooleanField(default=False)
    seizures = models.BooleanField(default=False)
    weight_loss = models.BooleanField(default=False)
    night_sweats = models.BooleanField(default=False)
    pale_skin = models.BooleanField(default=False)
    itching = models.BooleanField(default=False)
    blisters = models.BooleanField(default=False)
    difficulty_swallowing = models.BooleanField(default=False)

    # Image for malnutrition detection
    patient_image = models.ImageField(upload_to='patient_images/', blank=True, null=True)


    def __str__(self):
        return f"{self.patient_id} - {self.age_months}mo"

class EmergencyAlert(models.Model):
    STATUS_CHOICES = [
        ('SENT', 'Sent'),
        ('FAILED', 'Failed'),
    ]

    created_at = models.DateTimeField(auto_now_add=True)

    # Optional context
    patient_id = models.CharField(max_length=20, blank=True, null=True)
    age_months = models.PositiveIntegerField(blank=True, null=True)
    location_text = models.CharField(max_length=255, blank=True, null=True)

    # Simulated sending
    hospital_name = models.CharField(max_length=120, default='Nearby City Hospital')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SENT')
    payload_json = models.JSONField(blank=True, null=True)

    def __str__(self):
        loc = self.location_text or 'N/A'
        pid = self.patient_id or 'Unknown patient'
        return f"EmergencyAlert({pid}) @ {loc} -> {self.hospital_name}"


class Diagnosis(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='diagnoses')
    created_at = models.DateTimeField(auto_now_add=True)

    # AI Predictions (0-100 probability)
    pneumonia_prob = models.FloatField(default=0.0)
    diarrhea_prob = models.FloatField(default=0.0)
    malnutrition_prob = models.FloatField(default=0.0)
    sepsis_prob = models.FloatField(default=0.0)

    # Risk Flags
    sam_flag = models.BooleanField(default=False, help_text="Severe Acute Malnutrition")
    recurring_infection_flag = models.BooleanField(default=False)
    immunization_delay_flag = models.BooleanField(default=False)

    # Primary diagnosis
    primary_diagnosis = models.CharField(max_length=50, blank=True)
    confidence_score = models.FloatField(default=0.0)
    risk_level = models.CharField(max_length=20, default='LOW')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.patient.patient_id} - {self.primary_diagnosis}"
