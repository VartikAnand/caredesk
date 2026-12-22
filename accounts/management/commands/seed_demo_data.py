import os
from datetime import date, datetime, time
from decimal import Decimal

from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from accounts.models import AdminProfile, DoctorProfile, NurseProfile, UserProfile
from admissions.models import Admission
from billing.models import Billing
from consultations.models import Consultation, MedicalRecord, Prescription, PrescriptionItem
from departments.models import Department, Room
from inventory.models import InventoryMedicine
from patients.models import Patient


class Command(BaseCommand):
    help = 'Create an environment-configured demo superuser and synthetic records.'

    def handle(self, *args, **options):
        if os.environ.get('DEMO_MODE', '').strip().lower() not in {'1', 'true', 'yes'}:
            raise CommandError('Set DEMO_MODE=True only in a synthetic-data demo deployment.')

        credentials = {
            'admin': (
                os.environ.get('DEMO_SUPERUSER_USERNAME', '').strip(),
                os.environ.get('DEMO_SUPERUSER_PASSWORD', ''),
            ),
            'doctor': (
                os.environ.get('DEMO_DOCTOR_USERNAME', '').strip(),
                os.environ.get('DEMO_DOCTOR_PASSWORD', ''),
            ),
            'nurse': (
                os.environ.get('DEMO_NURSE_USERNAME', '').strip(),
                os.environ.get('DEMO_NURSE_PASSWORD', ''),
            ),
        }
        if any(not username or not password for username, password in credentials.values()):
            raise CommandError(
                'Set username and password environment variables for the demo admin, doctor, and nurse.'
            )

        usernames = [username for username, _ in credentials.values()]
        if len(set(usernames)) != len(usernames):
            raise CommandError('Demo admin, doctor, and nurse usernames must be different.')

        for username, password in credentials.values():
            try:
                validate_password(password, user=User(username=username))
            except ValidationError as error:
                raise CommandError('; '.join(error.messages)) from error

        username, password = credentials['admin']

        existing_admin = User.objects.filter(username=username).first()
        if existing_admin and not existing_admin.is_superuser:
            raise CommandError(
                'Refusing to promote an existing non-superuser account; choose a new demo username.'
            )

        with transaction.atomic():
            admin_user, _ = User.objects.get_or_create(username=username)
            admin_user.is_active = True
            admin_user.is_staff = True
            admin_user.is_superuser = True
            admin_user.set_password(password)
            admin_user.save()
            AdminProfile.objects.get_or_create(user=admin_user)

            general_medicine, _ = Department.objects.get_or_create(
                department_name='DEMO - General Medicine'
            )
            cardiology, _ = Department.objects.get_or_create(
                department_name='DEMO - Cardiology'
            )
            room_one, _ = Room.objects.get_or_create(
                room_number='DEMO-101',
                defaults={
                    'department': general_medicine,
                    'room_type': 'Private',
                    'status': 'Available',
                    'daily_rate': Decimal('125.00'),
                },
            )
            room_two, _ = Room.objects.get_or_create(
                room_number='DEMO-102',
                defaults={
                    'department': cardiology,
                    'room_type': 'Ward',
                    'status': 'Available',
                    'daily_rate': Decimal('75.00'),
                },
            )

            doctor_one = self._get_demo_doctor(
                username=credentials['doctor'][0],
                password=credentials['doctor'][1],
                first_name='Casey',
                last_name='Morgan',
                department=general_medicine,
                specialization='General Medicine',
                license_number='DEMO-LICENSE-001',
                contact_number='000-000-0101',
                daily_rate=Decimal('200.00'),
            )
            self._get_demo_nurse(
                username=credentials['nurse'][0],
                password=credentials['nurse'][1],
                department=general_medicine,
            )
            doctor_two = self._get_demo_doctor(
                username='demo.doctor.taylor',
                password=None,
                first_name='Robin',
                last_name='Taylor',
                department=cardiology,
                specialization='Cardiology',
                license_number='DEMO-LICENSE-002',
                contact_number='000-000-0102',
                daily_rate=Decimal('250.00'),
            )

            patient_one, _ = Patient.objects.get_or_create(
                patient_name='DEMO PATIENT - Alex Example',
                dateofbirth=date(1990, 5, 12),
                defaults={'status': 'Active'},
            )
            patient_two, _ = Patient.objects.get_or_create(
                patient_name='DEMO PATIENT - Jordan Example',
                dateofbirth=date(1985, 9, 22),
                defaults={'status': 'Active'},
            )

            medicine, _ = InventoryMedicine.objects.get_or_create(
                medicine_name='DEMO MEDICINE - Sample Tablets',
                defaults={
                    'category': 'Demo',
                    'quantity': 100,
                    'unit': 'tablet',
                    'expiry_date': date(2027, 12, 31),
                    'unit_price': Decimal('12.50'),
                },
            )

            prescription_one, _ = Prescription.objects.get_or_create(
                patient=patient_one,
                doctor=doctor_one,
                prescription_date=date(2026, 12, 10),
                defaults={
                    'total_items': 1,
                    'remarks': 'SYNTHETIC DEMO DATA - sample prescription.',
                },
            )
            prescription_two, _ = Prescription.objects.get_or_create(
                patient=patient_two,
                doctor=doctor_two,
                prescription_date=date(2026, 12, 12),
                defaults={
                    'total_items': 1,
                    'remarks': 'SYNTHETIC DEMO DATA - sample prescription.',
                },
            )
            for prescription in (prescription_one, prescription_two):
                PrescriptionItem.objects.get_or_create(
                    prescription=prescription,
                    medicine=medicine,
                    defaults={'quantity': 2, 'unit_price': Decimal('12.50')},
                )

            Consultation.objects.get_or_create(
                patient=patient_one,
                doctor=doctor_one,
                consultation_date=date(2026, 12, 10),
                consultation_time=time(9, 0),
                defaults={
                    'prescription': prescription_one,
                    'status': 'Completed',
                    'remarks': 'SYNTHETIC DEMO DATA - routine follow-up.',
                },
            )
            consultation_two, _ = Consultation.objects.get_or_create(
                patient=patient_two,
                doctor=doctor_two,
                consultation_date=date(2026, 12, 12),
                consultation_time=time(10, 30),
                defaults={
                    'prescription': prescription_two,
                    'status': 'Completed',
                    'remarks': 'SYNTHETIC DEMO DATA - routine review.',
                },
            )

            MedicalRecord.objects.get_or_create(
                patient=patient_one,
                doctor=doctor_one,
                record_date=date(2026, 12, 10),
                defaults={
                    'diagnosis': 'SYNTHETIC DEMO DATA - sample diagnosis A.',
                    'notes': 'Fictional record for interface demonstration only.',
                },
            )
            MedicalRecord.objects.get_or_create(
                patient=patient_two,
                doctor=doctor_two,
                record_date=date(2026, 12, 12),
                defaults={
                    'diagnosis': 'SYNTHETIC DEMO DATA - sample diagnosis B.',
                    'notes': 'Fictional record for interface demonstration only.',
                },
            )

            active_admission, _ = Admission.objects.get_or_create(
                patient=patient_one,
                admitted_in=timezone.make_aware(datetime(2026, 12, 18, 8, 0)),
                defaults={
                    'room': room_one,
                    'attending_doctor': doctor_one,
                    'status': 'Active',
                    'remarks': 'SYNTHETIC DEMO DATA - sample active admission.',
                },
            )
            discharged_admission, _ = Admission.objects.get_or_create(
                patient=patient_two,
                admitted_in=timezone.make_aware(datetime(2026, 12, 1, 8, 0)),
                defaults={
                    'room': room_two,
                    'attending_doctor': doctor_two,
                    'admitted_out': timezone.make_aware(datetime(2026, 12, 3, 10, 0)),
                    'status': 'Discharged',
                    'remarks': 'SYNTHETIC DEMO DATA - sample discharged admission.',
                },
            )

            Billing.objects.get_or_create(
                patient=patient_one,
                admission=active_admission,
                prescription=prescription_one,
                defaults={'payment_status': 'Unpaid'},
            )
            Billing.objects.get_or_create(
                patient=patient_two,
                admission=discharged_admission,
                consultation=consultation_two,
                prescription=prescription_two,
                defaults={'payment_status': 'Paid'},
            )

        self.stdout.write(self.style.SUCCESS('Demo superuser and synthetic records are ready.'))

    @staticmethod
    def _get_demo_doctor(
        username,
        password,
        first_name,
        last_name,
        department,
        specialization,
        license_number,
        contact_number,
        daily_rate,
    ):
        user = User.objects.filter(username=username).first()
        created = user is None
        if user:
            profile = UserProfile.objects.filter(user=user).first()
            if (
                user.is_superuser
                or user.is_staff
                or not profile
                or profile.role != 'Doctor'
                or not DoctorProfile.objects.filter(user=user).exists()
            ):
                raise CommandError('Refusing to reuse a non-demo account for the demo doctor.')
        else:
            user = User.objects.create_user(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=f'{username}@example.invalid',
            )
            UserProfile.objects.create(user=user, role='Doctor')

        user.is_active = True
        if password:
            user.set_password(password)
        elif created:
            user.set_unusable_password()
        user.save()
        doctor, _ = DoctorProfile.objects.get_or_create(
            user=user,
            defaults={
                'department': department,
                'specialization': specialization,
                'license_number': license_number,
                'contact_number': contact_number,
                'daily_rate': daily_rate,
            },
        )
        return doctor

    @staticmethod
    def _get_demo_nurse(username, password, department):
        user = User.objects.filter(username=username).first()
        if user:
            profile = UserProfile.objects.filter(user=user).first()
            if (
                user.is_superuser
                or user.is_staff
                or not profile
                or profile.role != 'Nurse'
                or not NurseProfile.objects.filter(user=user).exists()
            ):
                raise CommandError('Refusing to reuse a non-demo account for the demo nurse.')
        else:
            user = User.objects.create_user(
                username=username,
                email=f'{username}@example.invalid',
            )
            UserProfile.objects.create(user=user, role='Nurse')
            NurseProfile.objects.create(
                user=user,
                department=department,
                shift_schedule='Demo shift',
                contact_number='000-000-0103',
            )

        user.is_active = True
        user.set_password(password)
        user.save()
