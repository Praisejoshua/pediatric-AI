from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('pediatric_ai', '0003_add_patient_fields_to_emergencyalert'),
    ]

    operations = [
        migrations.AddField(model_name='patient', name='blisters', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='body_aches', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='chills', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='dehydration', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='difficulty_breathing', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='difficulty_swallowing', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='ear_pain', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='excessive_crying_or_irritability', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='fatigue_or_weakness', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='headache', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='high_temperature', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='itching', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='joint_pain', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='loss_of_appetite', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='night_sweats', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='pale_skin', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='red_or_watery_eyes', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='rash_or_skin_spots', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='runny_nose', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='seizures', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='sneezing', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='sore_throat', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='stomach_pain', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='swollen_glands', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='weight_loss', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='excessive_crying_or_irritability', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='rash_or_skin_spots', field=models.BooleanField(default=False)),
        migrations.AddField(model_name='patient', name='difficulty_swallowing', field=models.BooleanField(default=False)),
    ]

