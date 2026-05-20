# Pediatric Disease Diagnostic AI System

A Django-based web application for AI-powered pediatric disease diagnosis. The system uses rule-based AI algorithms to detect:

- **Pneumonia** (based on cough, fever, wheezing)
- **Diarrheal Disease** (based on diarrhea duration, vomiting, dehydration signs)
- **Malnutrition** (based on MUAC measurements, weight-for-age, optional image analysis)
- **Neonatal Sepsis** (based on age, fever, lethargy, poor feeding)

## AI Risk Flags

The system automatically flags:
- ✋ **Severe Acute Malnutrition (SAM)** - When MUAC < 11.5cm or malnutrition probability > 70%
- 🦠 **Recurring Infections** - When multiple infectious diseases show high probability
- 💉 **Delayed Immunization** - Based on age thresholds

## Tech Stack

- **Backend:** Python 3.8+, Django 4.2
- **Frontend:** HTML5, Tailwind CSS, Chart.js, Font Awesome
- **Database:** SQLite (default, can be upgraded to PostgreSQL)
- **AI Engine:** Custom Python rule-based system (placeholder for future ML integration)

## Quick Start (5 minutes)

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 2. Setup Database

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

### 4. Run Server

```bash
python manage.py runserver
```

### 5. Open in Browser

Go to: `http://127.0.0.1:8000/`

## Usage

1. **Enter Patient Data:**
   - Age (months)
   - Weight (kg)
   - MUAC - Mid-Upper Arm Circumference (cm)

2. **Select Symptoms:**
   - Check relevant symptoms from the list

3. **Upload Image (Optional):**
   - Upload a patient photo for visual malnutrition assessment

4. **Click "Run AI Diagnosis":**
   - View probability scores for all 4 diseases
   - Check risk flags
   - See confidence levels

5. **Generate Demo Data:**
   - Click "Generate Demo Patient" for instant random data

## Project Structure

```
pediatric_ai_system/
├── manage.py
├── requirements.txt
├── pediatric_ai_system/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── pediatric_ai/
│   ├── models.py          # Patient & Diagnosis models
│   ├── views.py           # Django views
│   ├── urls.py            # App URLs
│   ├── forms.py           # Django forms
│   ├── ai_engine.py       # AI diagnosis logic
│   └── admin.py           # Admin configuration
├── templates/
│   └── dashboard.html     # Main dashboard template
└── static/
    ├── css/
    │   └── style.css      # Custom styles
    └── js/
        └── main.js        # Frontend logic
```

## AI Algorithm Details

The current AI uses **medical heuristics** based on WHO guidelines:

### Pneumonia Detection
- Cough (+35%)
- Fever (+25%)
- Wheezing (+30%)
- Age < 2 years (+10%)

### Malnutrition Detection
- MUAC < 11.0cm (+50%) - Severe
- MUAC < 11.5cm (+30%) - Moderate
- Weight-for-age < 80% (+15%)
- Visual analysis (+10%)

### Diarrheal Disease
- Diarrhea > 3 days (+50%)
- Vomiting (+20%)
- Fever (+15%)
- Lethargy (+15%)

### Neonatal Sepsis
- Age < 1 month (+35%)
- Fever (+25%)
- Lethargy (+30%)
- Poor feeding (+25%)

## Future Enhancements

- [ ] Integrate real ML models (TensorFlow/PyTorch)
- [ ] Add patient history tracking
- [ ] Export reports to PDF
- [ ] Multi-language support
- [ ] Mobile app companion
- [ ] HL7/FHIR integration for EHR systems

## For Your Presentation

**Key Points to Highlight:**

1. **Real-time Analysis:** AJAX-based diagnosis without page reload
2. **Visual Feedback:** Animated scanning line for image analysis
3. **Risk Stratification:** Color-coded risk levels (Green/Yellow/Red)
4. **Data Persistence:** All cases saved to SQLite database
5. **Responsive Design:** Works on desktop, tablet, and mobile
6. **Extensible:** Easy to swap rule-based AI with real ML models

**Demo Flow:**
1. Click "Generate Demo Patient" → Shows random data
2. Modify symptoms → Click "Run AI Diagnosis"
3. Watch the scan animation (if image uploaded)
4. Show probability bars updating
5. Highlight risk flags turning red
6. Show new case appearing in table

## License

MIT License - For educational and demonstration purposes.
