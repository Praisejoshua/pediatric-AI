
"""
Pediatric Disease Diagnostic AI Engine
Simulates ML predictions using medical heuristics and rule-based systems
"""

import random
import numpy as np

class PediatricDiagnosisAI:
    """
    AI Engine for diagnosing pediatric diseases (heuristic-based):
    - Pneumonia
    - Diarrheal Disease
    - Malnutrition
    - Neonatal Sepsis
    - Malaria
    - Measles
    - Chickenpox
    - Asthma
    - Typhoid Fever
    - COVID-19
    - Influenza
    """

    @staticmethod
    def predict_pneumonia(age_months, symptoms):
        """
        Predict pneumonia probability based on clinical signs
        WHO criteria: Cough + Fever + Fast breathing/Wheezing
        """
        probability = 0.0

        # Key symptoms
        if symptoms.get('cough'):
            probability += 35
        if symptoms.get('fever'):
            probability += 25
        if symptoms.get('wheezing'):
            probability += 30

        # Age factor (higher risk < 2 years)
        if age_months < 24:
            probability += 10

        # Add some randomness to simulate ML confidence variation
        probability += random.uniform(-5, 10)

        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_diarrheal_disease(symptoms):
        """
        Predict diarrheal disease based on symptoms
        """
        probability = 0.0

        if symptoms.get('diarrhea'):
            probability += 50
        if symptoms.get('vomiting'):
            probability += 20
        if symptoms.get('fever'):
            probability += 15
        if symptoms.get('lethargy'):
            probability += 15  # Dehydration sign

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_malnutrition(age_months, weight_kg, muac_cm, has_image=False):
        """
        Predict malnutrition using WHO standards:
        - MUAC < 11.5 cm = Moderate Acute Malnutrition
        - MUAC < 11.0 cm = Severe Acute Malnutrition
        - Weight-for-Age < 80% = Underweight
        """
        probability = 0.0

        # MUAC-based scoring (WHO standard for children 6-59 months)
        if muac_cm < 11.0:
            probability += 50  # Severe
        elif muac_cm < 11.5:
            probability += 30  # Moderate
        elif muac_cm < 12.5:
            probability += 10  # At risk

        # Weight-for-Age calculation (simplified)
        # Expected weight ~ age/12 * 2 + 4 (very rough estimate)
        expected_weight = (age_months / 12) * 2 + 4
        weight_ratio = (weight_kg / expected_weight) * 100

        if weight_ratio < 70:
            probability += 30
        elif weight_ratio < 80:
            probability += 15

        # Visual analysis bonus (simulated)
        if has_image:
            probability += 10

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_sepsis(age_months, symptoms):
        """Predict neonatal sepsis (mainly for < 1 month, but can occur later)."""
        probability = 0.0

        # Age is major factor
        if age_months < 1:
            probability += 35
        elif age_months < 3:
            probability += 15

        if symptoms.get('fever'):
            probability += 25
        if symptoms.get('lethargy'):
            probability += 30
        if symptoms.get('poor_feeding'):
            probability += 25
        if symptoms.get('skin_rash'):
            probability += 10  # Possible infection source

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_malaria(age_months, symptoms):
        """Heuristic malaria probability.

        Common: fever + chills/body aches; may have fatigue and sometimes vomiting/diarrhea.
        """
        probability = 0.0

        if symptoms.get('fever'):
            probability += 45
        if symptoms.get('chills'):
            probability += 20
        if symptoms.get('body_aches'):
            probability += 15
        if symptoms.get('headache'):
            probability += 10
        if symptoms.get('fatigue_or_weakness'):
            probability += 10
        if symptoms.get('vomiting'):
            probability += 8
        if symptoms.get('diarrhea'):
            probability += 8
        if symptoms.get('pale_skin'):
            probability += 8
        if age_months < 24:
            probability += 5

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_measles(age_months, symptoms):
        """Heuristic measles probability.

        Common: fever, cough/runny nose/sneezing/sore throat, red/watery eyes, rash.
        """
        probability = 0.0

        if symptoms.get('fever'):
            probability += 35
        if symptoms.get('cough'):
            probability += 15
        if symptoms.get('runny_nose'):
            probability += 10
        if symptoms.get('sneezing'):
            probability += 6
        if symptoms.get('sore_throat'):
            probability += 6
        if symptoms.get('red_or_watery_eyes'):
            probability += 15
        if symptoms.get('rash_or_skin_spots'):
            probability += 25
        if age_months < 60:
            probability += 5

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_chickenpox(age_months, symptoms):
        """Heuristic chickenpox probability.

        Common: itchy vesicular rash/blisters, fever, fatigue.
        """
        probability = 0.0

        if symptoms.get('fever'):
            probability += 25
        if symptoms.get('rash_or_skin_spots'):
            probability += 25
        if symptoms.get('itching'):
            probability += 20
        if symptoms.get('blisters'):
            probability += 25
        if symptoms.get('fatigue_or_weakness'):
            probability += 10

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_asthma(symptoms):
        """Heuristic asthma probability.

        Common: persistent cough, wheezing, difficulty breathing.
        """
        probability = 0.0

        if symptoms.get('wheezing'):
            probability += 45
        if symptoms.get('cough'):
            probability += 25
        if symptoms.get('difficulty_breathing'):
            probability += 25
        if symptoms.get('poor_feeding'):
            probability += 5

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_typhoid_fever(symptoms):
        """Heuristic typhoid fever probability.

        Common: high temperature/fever + stomach pain + diarrhea/vomiting + loss of appetite.
        """
        probability = 0.0

        if symptoms.get('high_temperature'):
            probability += 25
        if symptoms.get('fever'):
            probability += 25
        if symptoms.get('stomach_pain'):
            probability += 20
        if symptoms.get('vomiting'):
            probability += 15
        if symptoms.get('diarrhea'):
            probability += 15
        if symptoms.get('loss_of_appetite'):
            probability += 10
        if symptoms.get('fatigue_or_weakness'):
            probability += 10
        if symptoms.get('headache'):
            probability += 8

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_covid19(symptoms):
        """Heuristic COVID-19 probability.

        Common: fever + cough + runny nose/sneezing/sore throat + difficulty breathing.
        """
        probability = 0.0

        if symptoms.get('fever'):
            probability += 30
        if symptoms.get('high_temperature'):
            probability += 10
        if symptoms.get('cough'):
            probability += 25
        if symptoms.get('runny_nose'):
            probability += 10
        if symptoms.get('sneezing'):
            probability += 6
        if symptoms.get('sore_throat'):
            probability += 10
        if symptoms.get('difficulty_breathing'):
            probability += 20
        if symptoms.get('wheezing'):
            probability += 10
        if symptoms.get('vomiting'):
            probability += 8
        if symptoms.get('diarrhea'):
            probability += 8

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))

    @staticmethod
    def predict_influenza(symptoms):
        """Heuristic influenza probability.

        Common: fever + chills/body aches + headache + cough + runny nose.
        """
        probability = 0.0

        if symptoms.get('fever'):
            probability += 30
        if symptoms.get('high_temperature'):
            probability += 10
        if symptoms.get('chills'):
            probability += 20
        if symptoms.get('body_aches'):
            probability += 20
        if symptoms.get('headache'):
            probability += 10
        if symptoms.get('cough'):
            probability += 20
        if symptoms.get('runny_nose'):
            probability += 10
        if symptoms.get('sore_throat'):
            probability += 8

        # Some GI symptoms can occur
        if symptoms.get('vomiting'):
            probability += 8
        if symptoms.get('diarrhea'):
            probability += 8

        probability += random.uniform(-5, 10)
        return min(100.0, max(0.0, probability))


    @classmethod
    def diagnose(cls, patient_data):
        """
        Run full diagnostic suite on patient data
        Returns dict with probabilities and risk flags
        """
        age = patient_data['age_months']
        weight = patient_data['weight_kg']
        muac = patient_data['muac_cm']
        symptoms = {
            # Core respiratory / GI / systemic
            'cough': patient_data.get('cough', False),
            'fever': patient_data.get('fever', False),
            'diarrhea': patient_data.get('diarrhea', False),
            'vomiting': patient_data.get('vomiting', False),
            'lethargy': patient_data.get('lethargy', False),
            'wheezing': patient_data.get('wheezing', False),
            'poor_feeding': patient_data.get('poor_feeding', False),

            # Rash / skin
            'skin_rash': patient_data.get('skin_rash', False),
            'rash_or_skin_spots': patient_data.get('rash_or_skin_spots', False),
            'itching': patient_data.get('itching', False),
            'blisters': patient_data.get('blisters', False),
            'pale_skin': patient_data.get('pale_skin', False),

            # ENT / eyes
            'runny_nose': patient_data.get('runny_nose', False),
            'sneezing': patient_data.get('sneezing', False),
            'sore_throat': patient_data.get('sore_throat', False),
            'red_or_watery_eyes': patient_data.get('red_or_watery_eyes', False),
            'ear_pain': patient_data.get('ear_pain', False),
            'difficulty_swallowing': patient_data.get('difficulty_swallowing', False),
            'swollen_glands': patient_data.get('swollen_glands', False),

            # Respiratory severity
            'difficulty_breathing': patient_data.get('difficulty_breathing', False),

            # Systemic / neuro / pain
            'chills': patient_data.get('chills', False),
            'body_aches': patient_data.get('body_aches', False),
            'headache': patient_data.get('headache', False),
            'joint_pain': patient_data.get('joint_pain', False),
            'fatigue_or_weakness': patient_data.get('fatigue_or_weakness', False),
            'high_temperature': patient_data.get('high_temperature', False),
            'night_sweats': patient_data.get('night_sweats', False),
            'loss_of_appetite': patient_data.get('loss_of_appetite', False),
            'stomach_pain': patient_data.get('stomach_pain', False),
            'weight_loss': patient_data.get('weight_loss', False),
            'excessive_crying_or_irritability': patient_data.get('excessive_crying_or_irritability', False),
            'dehydration': patient_data.get('dehydration', False),
            'seizures': patient_data.get('seizures', False),
        }

        has_image = patient_data.get('has_image', False)

        # Get individual predictions
        pneumonia = cls.predict_pneumonia(age, symptoms)
        diarrhea = cls.predict_diarrheal_disease(symptoms)
        malnutrition = cls.predict_malnutrition(age, weight, muac, has_image)
        sepsis = cls.predict_sepsis(age, symptoms)

        malaria = cls.predict_malaria(age, symptoms)
        measles = cls.predict_measles(age, symptoms)
        chickenpox = cls.predict_chickenpox(age, symptoms)
        asthma = cls.predict_asthma(symptoms)
        typhoid_fever = cls.predict_typhoid_fever(symptoms)
        covid19 = cls.predict_covid19(symptoms)
        influenza = cls.predict_influenza(symptoms)

        # Determine primary diagnosis
        diseases = [
            ('Pneumonia', pneumonia),
            ('Diarrheal Disease', diarrhea),
            ('Malnutrition', malnutrition),
            ('Neonatal Sepsis', sepsis),
            ('Malaria', malaria),
            ('Measles', measles),
            ('Chickenpox', chickenpox),
            ('Asthma', asthma),
            ('Typhoid Fever', typhoid_fever),
            ('COVID-19', covid19),
            ('Influenza', influenza),
        ]

        diseases.sort(key=lambda x: x[1], reverse=True)
        primary_diagnosis, primary_confidence = diseases[0]

        # Risk Flags
        # SAM: MUAC < 11.5 or Malnutrition prob > 70
        sam_flag = muac < 11.5 or malnutrition > 70

        # Recurring infections: Multiple high probability infectious diseases
        infectious_count = sum(1 for name, prob in diseases if prob > 60 and name not in ['Malnutrition'])
        recurring_infection_flag = infectious_count >= 2

        # Immunization delay: Age > 2 months (simplified check)
        immunization_delay_flag = age > 2


        # Risk level
        if primary_confidence > 75:
            risk_level = 'HIGH'
        elif primary_confidence > 50:
            risk_level = 'MODERATE'
        else:
            risk_level = 'LOW'

        return {
            'pneumonia_prob': round(pneumonia, 1),
            'diarrhea_prob': round(diarrhea, 1),
            'malnutrition_prob': round(malnutrition, 1),
            'sepsis_prob': round(sepsis, 1),
            'primary_diagnosis': primary_diagnosis,
            'confidence_score': round(primary_confidence, 1),
            'risk_level': risk_level,
            'sam_flag': sam_flag,
            'recurring_infection_flag': recurring_infection_flag,
            'immunization_delay_flag': immunization_delay_flag,
            'all_diseases': diseases
        }
