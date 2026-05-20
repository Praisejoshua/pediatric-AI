from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('pediatric_ai', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='EmergencyAlert',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('patient_id', models.CharField(blank=True, max_length=20, null=True)),
                ('age_months', models.PositiveIntegerField(blank=True, null=True)),
                ('location_text', models.CharField(blank=True, max_length=255, null=True)),
                ('hospital_name', models.CharField(default='Nearby City Hospital', max_length=120)),
                ('status', models.CharField(choices=[('SENT', 'Sent'), ('FAILED', 'Failed')], default='SENT', max_length=20)),
                ('payload_json', models.JSONField(blank=True, null=True)),
            ],
        ),
    ]

