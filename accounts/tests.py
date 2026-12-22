from datetime import date
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import SimpleTestCase, TestCase
from unittest.mock import patch
from hospital_project import branding
from django.contrib.auth.models import User
from django.urls import reverse
from admissions.models import Admission
from billing.models import Billing
from consultations.models import MedicalRecord
from departments.models import Department
from patients.models import Patient
from accounts.models import DoctorProfile, NurseProfile


class BrandingTests(SimpleTestCase):
    def test_configuration_controls_rendered_name_wordmark_and_favicon(self):
        with patch.multiple(branding, APP_NAME='Example Clinic',
                            APP_DESCRIPTION='Clinic workspace',
                            APP_WORDMARK='images/example-wordmark.svg',
                            APP_FAVICON='images/example-icon.svg'):
            response = self.client.get(reverse('login'))
        self.assertContains(response, '<title>Sign In | Example Clinic</title>', html=True)
        self.assertContains(response, 'Clinic workspace')
        self.assertContains(response, '/static/images/example-wordmark.svg', count=2)
        self.assertContains(response, '/static/images/example-icon.svg')
        self.assertNotContains(response, 'CareDesk')

    def test_logo_only_mode_uses_configured_name_as_text(self):
        with patch.multiple(branding, APP_NAME='Example Clinic', APP_WORDMARK='',
                            APP_LOGO='images/example-mark.svg'):
            response = self.client.get(reverse('login'))
        self.assertContains(response, '<span>Example Clinic</span>', count=2, html=True)
        self.assertContains(response, '/static/images/example-mark.svg', count=2)
        self.assertNotContains(response, 'caredesk-v2-lockup')

    def test_favicon_defaults_to_logo_if_not_configured(self):
        with patch.multiple(branding, APP_FAVICON='', APP_LOGO='images/example-mark.svg'):
            response = self.client.get(reverse('login'))
        self.assertContains(response, 'sizes="any" href="/static/images/example-mark.svg"')


class WorkspaceTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user(username='workspace_admin', is_superuser=True)
        self.client.force_login(self.admin)

    def test_dashboard_counts_database_records(self):
        Patient.objects.create(patient_name='Example Patient', dateofbirth=date(2000, 1, 1))
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['patient_count'], 1)
        self.assertEqual(response.context['active_admission_count'], 0)
        self.assertContains(response, 'Outstanding bills')

    def test_super_admin_tables_have_clear_titles_and_scroll_regions(self):
        response = self.client.get(reverse('index'))

        for title in (
            'Patients',
            'Doctors',
            'Consultations',
            'Medical records',
            'Prescriptions',
            'Admissions',
            'Billing',
        ):
            with self.subTest(title=title):
                self.assertContains(response, f'<h3 class="admin-record-card__title">{title}</h3>')

        self.assertContains(response, 'aria-label="Super-admin data tables"')
        self.assertContains(response, 'aria-label="Consultation records; scroll horizontally to view all columns"')

    def test_seed_command_requires_explicit_demo_credentials(self):
        with patch.dict('os.environ', {}, clear=True):
            with self.assertRaises(CommandError):
                call_command('seed_demo_data')
        self.assertFalse(User.objects.filter(username='demo_admin').exists())

    def test_seed_command_requires_demo_mode_even_with_credentials(self):
        credentials = {
            'DEMO_SUPERUSER_USERNAME': 'demo_admin',
            'DEMO_SUPERUSER_PASSWORD': 'test-passphrase-lorem-ipsum-2026',
            'DEMO_DOCTOR_USERNAME': 'demo.doctor.morgan',
            'DEMO_DOCTOR_PASSWORD': 'demo-doctor-passphrase-2026',
            'DEMO_NURSE_USERNAME': 'demo.nurse.jamie',
            'DEMO_NURSE_PASSWORD': 'demo-nurse-passphrase-2026',
        }
        with patch.dict('os.environ', credentials, clear=True):
            with self.assertRaises(CommandError):
                call_command('seed_demo_data')
        self.assertFalse(User.objects.filter(username='demo_admin').exists())

    def test_seed_command_will_not_promote_an_existing_regular_user(self):
        User.objects.create_user(username='demo_admin', password='regular-user-password')
        credentials = {
            'DEMO_MODE': 'true',
            'DEMO_SUPERUSER_USERNAME': 'demo_admin',
            'DEMO_SUPERUSER_PASSWORD': 'test-passphrase-lorem-ipsum-2026',
            'DEMO_DOCTOR_USERNAME': 'demo.doctor.morgan',
            'DEMO_DOCTOR_PASSWORD': 'demo-doctor-passphrase-2026',
            'DEMO_NURSE_USERNAME': 'demo.nurse.jamie',
            'DEMO_NURSE_PASSWORD': 'demo-nurse-passphrase-2026',
        }
        with patch.dict('os.environ', credentials):
            with self.assertRaises(CommandError):
                call_command('seed_demo_data')
        self.assertFalse(User.objects.get(username='demo_admin').is_superuser)

    def test_seeded_records_are_idempotent_and_visible_to_superusers(self):
        credentials = {
            'DEMO_MODE': 'true',
            'DEMO_SUPERUSER_USERNAME': 'demo_admin',
            'DEMO_SUPERUSER_PASSWORD': 'test-passphrase-lorem-ipsum-2026',
            'DEMO_DOCTOR_USERNAME': 'demo.doctor.morgan',
            'DEMO_DOCTOR_PASSWORD': 'demo-doctor-passphrase-2026',
            'DEMO_NURSE_USERNAME': 'demo.nurse.jamie',
            'DEMO_NURSE_PASSWORD': 'demo-nurse-passphrase-2026',
        }
        with patch.dict('os.environ', credentials):
            call_command('seed_demo_data')
            call_command('seed_demo_data')

        demo_admin = User.objects.get(username='demo_admin')
        self.assertTrue(demo_admin.is_superuser)
        self.assertTrue(demo_admin.check_password(credentials['DEMO_SUPERUSER_PASSWORD']))
        self.assertTrue(User.objects.get(username='demo.doctor.morgan').check_password(
            credentials['DEMO_DOCTOR_PASSWORD']
        ))
        self.assertTrue(User.objects.get(username='demo.nurse.jamie').check_password(
            credentials['DEMO_NURSE_PASSWORD']
        ))
        self.assertFalse(User.objects.get(username='demo.doctor.morgan').is_superuser)
        self.assertFalse(User.objects.get(username='demo.nurse.jamie').is_staff)
        self.assertEqual(NurseProfile.objects.filter(user__username='demo.nurse.jamie').count(), 1)
        self.assertEqual(Patient.objects.filter(patient_name__startswith='DEMO PATIENT').count(), 2)
        self.assertEqual(DoctorProfile.objects.filter(user__username__startswith='demo.doctor').count(), 2)
        self.assertEqual(MedicalRecord.objects.count(), 2)
        self.assertEqual(Admission.objects.count(), 2)
        self.assertEqual(Billing.objects.count(), 2)

        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Super-admin records')
        self.assertContains(response, 'DEMO PATIENT - Alex Example')
        self.assertContains(response, 'SYNTHETIC DEMO DATA - sample diagnosis A.')
        self.assertContains(response, 'Unpaid')
        self.assertIn('no-store', response['Cache-Control'])

    def test_demo_login_buttons_are_shown_when_credentials_are_configured(self):
        self.client.logout()
        credentials = {
            'DEMO_SUPERUSER_USERNAME': 'demo_admin',
            'DEMO_SUPERUSER_PASSWORD': 'test-passphrase-lorem-ipsum-2026',
            'DEMO_DOCTOR_USERNAME': 'demo.doctor.morgan',
            'DEMO_DOCTOR_PASSWORD': 'demo-doctor-passphrase-2026',
            'DEMO_NURSE_USERNAME': 'demo.nurse.jamie',
            'DEMO_NURSE_PASSWORD': 'demo-nurse-passphrase-2026',
        }
        with patch.dict('os.environ', credentials, clear=True):
            with self.settings(DEMO_MODE=False):
                response = self.client.get(reverse('login'))
                self.assertContains(response, 'Admin demo')
                self.assertContains(response, 'Doctor demo')
                self.assertContains(response, 'Nurse demo')
                self.assertContains(response, 'data-demo-password=')
                self.assertContains(response, 'querySelector(\'form\').requestSubmit()')
                self.assertNotContains(response, 'Patient demo')

        with patch.dict('os.environ', {}, clear=True):
            with self.settings(DEMO_MODE=True):
                response = self.client.get(reverse('login'))
                self.assertNotContains(response, 'Demo access')
                self.assertNotContains(response, 'data-demo-password')

    def test_empty_department_list_explains_setup_for_both_staff_forms(self):
        for name in ['doctor_add', 'nurse_add']:
            with self.subTest(name=name):
                response = self.client.get(reverse(name))
                self.assertContains(response, 'Create a department first')
                self.assertContains(response, reverse('department_add'))
                self.assertTrue(response.context['form'].fields['department'].widget.attrs['disabled'])

    def test_department_choices_are_available_after_setup(self):
        Department.objects.create(department_name='General Medicine')
        for name in ['doctor_add', 'nurse_add']:
            with self.subTest(name=name):
                response = self.client.get(reverse(name))
                self.assertNotContains(response, 'Create a department first')
                self.assertContains(response, 'General Medicine')
                self.assertNotIn('disabled', response.context['form'].fields['department'].widget.attrs)

    def test_dashboard_hides_admin_only_links_for_regular_users(self):
        user = User.objects.create_user(username='workspace_staff')
        Patient.objects.create(
            patient_name='Private Dashboard Patient',
            dateofbirth=date(2000, 1, 1),
        )
        self.client.force_login(user)
        response = self.client.get(reverse('index'))
        self.assertNotContains(response, reverse('doctor_list'))
        self.assertNotContains(response, reverse('inventory_home'))
        self.assertNotContains(response, 'Super-admin records')
        self.assertNotContains(response, 'Private Dashboard Patient')
        self.assertNotIn('all_patients', response.context)
        self.client.logout()
        self.assertRedirects(self.client.get(reverse('index')), '/login/?next=/')
