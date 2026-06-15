from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('staff', '0009_alter_staff_first_name_alter_staff_last_name'),
    ]

    operations = [
        migrations.CreateModel(
            name='StaffDocument',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('document_name', models.CharField(max_length=200)),
                ('document_type', models.CharField(
                    choices=[
                        ('resume', 'Resume'),
                        ('aadhaar', 'Aadhaar Card'),
                        ('pan', 'PAN Card'),
                        ('offer_letter', 'Offer Letter'),
                        ('certificate', 'Certificate'),
                        ('other', 'Other'),
                    ],
                    default='other',
                    max_length=50
                )),
                ('file', models.FileField(upload_to='staff/documents/')),
                ('status', models.CharField(
                    choices=[
                        ('pending', 'Pending'),
                        ('verified', 'Verified'),
                        ('rejected', 'Rejected'),
                    ],
                    default='pending',
                    max_length=20
                )),
                ('uploaded_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('notes', models.TextField(blank=True)),
                ('staff', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='staff_documents',
                    to='staff.staff'
                )),
            ],
            options={
                'db_table': 'staff_documents',
                'ordering': ['-uploaded_at'],
            },
        ),
    ]
