from datetime import date
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from departments.models import Department
from patients.models import Patient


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
        self.client.force_login(user)
        response = self.client.get(reverse('index'))
        self.assertNotContains(response, reverse('doctor_list'))
        self.assertNotContains(response, reverse('inventory_home'))
        self.client.logout()
        self.assertRedirects(self.client.get(reverse('index')), '/login/?next=/')
