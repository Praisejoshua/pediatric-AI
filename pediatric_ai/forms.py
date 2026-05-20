
from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = [
            'age_months', 'weight_kg', 'muac_cm', 'patient_image',
            'cough', 'fever', 'diarrhea', 'vomiting', 'lethargy', 'wheezing', 'skin_rash', 'poor_feeding',
            # extended symptoms
            'runny_nose', 'sneezing', 'sore_throat', 'rash_or_skin_spots',
            'stomach_pain', 'loss_of_appetite', 'fatigue_or_weakness',
            'difficulty_breathing', 'swollen_glands', 'headache', 'red_or_watery_eyes',
            'ear_pain', 'joint_pain', 'chills', 'excessive_crying_or_irritability',
            'dehydration', 'high_temperature', 'body_aches', 'seizures',
            'weight_loss', 'night_sweats', 'pale_skin', 'itching', 'blisters',
            'difficulty_swallowing'
        ]

        widgets = {
            'age_months': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Age in months'}),
            'weight_kg': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.1', 'placeholder': 'Weight in kg'}),
            'muac_cm': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.1', 'placeholder': 'MUAC in cm'}),
            'patient_image': forms.FileInput(attrs={'class': 'form-input', 'accept': 'image/*'}),
            'cough': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'fever': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'diarrhea': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'vomiting': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'lethargy': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'wheezing': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'skin_rash': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'poor_feeding': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
        }
