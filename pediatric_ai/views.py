
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib import messages
import uuid

from .models import Patient, Diagnosis, EmergencyAlert
from django.utils import timezone

from .forms import PatientForm
from .ai_engine import PediatricDiagnosisAI

def dashboard(request):
    """Main dashboard view"""
    recent_diagnoses = Diagnosis.objects.select_related('patient').all()[:10]

    # Stats for dashboard
    total_cases = Diagnosis.objects.count()
    high_risk_cases = Diagnosis.objects.filter(risk_level='HIGH').count()
    sam_cases = Diagnosis.objects.filter(sam_flag=True).count()

    context = {
        'form': PatientForm(),
        'recent_diagnoses': recent_diagnoses,
        'total_cases': total_cases,
        'high_risk_cases': high_risk_cases,
        'sam_cases': sam_cases,
    }
    return render(request, 'dashboard.html', context)

@require_http_methods(["POST"])
def analyze_patient(request):
    """Handle patient analysis request"""
    form = PatientForm(request.POST, request.FILES)

    if form.is_valid():
        # Save patient
        patient = form.save(commit=False)
        patient.patient_id = f"P{uuid.uuid4().hex[:8].upper()}"
        patient.save()

        # Prepare data for AI
        patient_data = {
            'age_months': patient.age_months,
            'weight_kg': float(patient.weight_kg),
            'muac_cm': float(patient.muac_cm),
            'cough': patient.cough,
            'fever': patient.fever,
            'diarrhea': patient.diarrhea,
            'vomiting': patient.vomiting,
            'lethargy': patient.lethargy,
            'wheezing': patient.wheezing,
            'skin_rash': patient.skin_rash,
            'poor_feeding': patient.poor_feeding,

            'runny_nose': patient.runny_nose,
            'sneezing': patient.sneezing,
            'sore_throat': patient.sore_throat,
            'rash_or_skin_spots': patient.rash_or_skin_spots,
            'stomach_pain': patient.stomach_pain,
            'loss_of_appetite': patient.loss_of_appetite,
            'fatigue_or_weakness': patient.fatigue_or_weakness,
            'difficulty_breathing': patient.difficulty_breathing,
            'swollen_glands': patient.swollen_glands,
            'headache': patient.headache,
            'red_or_watery_eyes': patient.red_or_watery_eyes,
            'ear_pain': patient.ear_pain,
            'joint_pain': patient.joint_pain,
            'chills': patient.chills,
            'excessive_crying_or_irritability': patient.excessive_crying_or_irritability,
            'dehydration': patient.dehydration,
            'high_temperature': patient.high_temperature,
            'body_aches': patient.body_aches,
            'seizures': patient.seizures,
            'weight_loss': patient.weight_loss,
            'night_sweats': patient.night_sweats,
            'pale_skin': patient.pale_skin,
            'itching': patient.itching,
            'blisters': patient.blisters,
            'difficulty_swallowing': patient.difficulty_swallowing,

            'has_image': bool(patient.patient_image),
        }

        # Run AI diagnosis
        ai_results = PediatricDiagnosisAI.diagnose(patient_data)

        # Save diagnosis
        diagnosis = Diagnosis.objects.create(
            patient=patient,
            pneumonia_prob=ai_results['pneumonia_prob'],
            diarrhea_prob=ai_results['diarrhea_prob'],
            malnutrition_prob=ai_results['malnutrition_prob'],
            sepsis_prob=ai_results['sepsis_prob'],
            primary_diagnosis=ai_results['primary_diagnosis'],
            confidence_score=ai_results['confidence_score'],
            risk_level=ai_results['risk_level'],
            sam_flag=ai_results['sam_flag'],
            recurring_infection_flag=ai_results['recurring_infection_flag'],
            immunization_delay_flag=ai_results['immunization_delay_flag'],
        )

        # Prepare chart data
        chart_data = {
            'labels': [d[0] for d in ai_results['all_diseases']],
            'data': [d[1] for d in ai_results['all_diseases']]
        }

        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'diagnosis': {
                    'patient_id': patient.patient_id,
                    'primary_diagnosis': ai_results['primary_diagnosis'],
                    'confidence': ai_results['confidence_score'],
                    'risk_level': ai_results['risk_level'],
                    'diseases': [
                        {'name': name, 'probability': prob} 
                        for name, prob in ai_results['all_diseases']
                    ],
                    'flags': {
                        'sam': ai_results['sam_flag'],
                        'infection': ai_results['recurring_infection_flag'],
                        'immunization': ai_results['immunization_delay_flag']
                    }
                },
                'chart_data': chart_data
            })

        messages.success(request, f"Analysis complete. Primary diagnosis: {ai_results['primary_diagnosis']}")
        return redirect('dashboard')

    else:
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': False, 'errors': form.errors}, status=400)
        return render(request, 'dashboard.html', {'form': form})

def get_stats(request):
    """API endpoint for dashboard statistics"""
    stats = {
        'total': Diagnosis.objects.count(),
        'high_risk': Diagnosis.objects.filter(risk_level='HIGH').count(),
        'sam': Diagnosis.objects.filter(sam_flag=True).count(),
        'avg_confidence': 0
    }

    diagnoses = Diagnosis.objects.all()
    if diagnoses.exists():
        avg_conf = sum(d.confidence_score for d in diagnoses) / len(diagnoses)
        stats['avg_confidence'] = round(avg_conf, 1)

    return JsonResponse(stats)

def generate_demo_patient(request):
    """Generate random patient data for demo purposes"""
    import random

    demo_data = {
        'age_months': random.randint(1, 60),
        'weight_kg': round(random.uniform(3, 20), 1),
        'muac_cm': round(random.uniform(9, 15), 1),
        'cough': random.choice([True, False]),
        'fever': random.choice([True, False]),
        'diarrhea': random.choice([True, False]),
        'vomiting': random.choice([True, False]),
        'lethargy': random.choice([True, False]),
        'wheezing': random.choice([True, False]),
        'skin_rash': random.choice([True, False]),
        'poor_feeding': random.choice([True, False]),
    }

    return JsonResponse(demo_data)


def trigger_emergency(request):
    """Simulate sending an emergency signal to a nearby hospital."""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'POST required'}, status=405)

    # Accept JSON or form-encoded
    if request.content_type and 'application/json' in request.content_type:
        import json
        try:
            data = json.loads(request.body.decode('utf-8') or '{}')
        except json.JSONDecodeError:
            data = {}
    else:
        data = request.POST

    patient_id = data.get('patient_id')
    location_text = data.get('location_text')
    age_months = data.get('age_months')

    # Build emergency payload
    payload = {
        'patient_id': patient_id,
        'age_months': age_months,
        'location_text': location_text,
        'timestamp': timezone.now().isoformat(),
        'source': 'PediatricAI-Dashboard',
    }

    alert = EmergencyAlert.objects.create(
        patient_id=patient_id,
        age_months=age_months if age_months is not None and str(age_months).isdigit() else None,
        location_text=location_text,
        hospital_name='Nearby City Hospital',
        status='SENT',
        payload_json=payload,
    )

    return JsonResponse({
        'success': True,
        'alert': {
            'id': alert.id,
            'created_at': alert.created_at.isoformat(),
            'patient_id': alert.patient_id,
            'age_months': alert.age_months,
            'location_text': alert.location_text,
            'hospital_name': alert.hospital_name,
            'status': alert.status,
        }
    })


def emergency_feed(request):
    """Return the latest emergency alerts for dashboard notifications."""
    if request.method != 'GET':
        return JsonResponse({'success': False, 'error': 'GET required'}, status=405)

    alerts = EmergencyAlert.objects.all().order_by('-created_at')[:15]

    data = [
        {
            'id': a.id,
            'created_at': a.created_at.isoformat(),
            'patient_id': a.patient_id,
            'age_months': a.age_months,
            'location_text': a.location_text,
            'hospital_name': a.hospital_name,
            'status': a.status,
        }
        for a in alerts
    ]

    return JsonResponse({'success': True, 'alerts': data})

