from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .forms import StudentForm
from .models import Department, Student


class StudentModelsTests(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name='Computer Science')

    def test_str_representations(self):
        student = Student.objects.create(
            name='Alice',
            email='alice@example.com',
            age=20,
            department=self.department,
        )
        self.assertEqual(str(self.department), 'Computer Science')
        self.assertEqual(str(student), 'Alice')

    def test_model_validates_age_and_email(self):
        student = Student(
            name='Bob',
            email='not-an-email',
            age=16,
            department=self.department,
        )
        with self.assertRaises(ValidationError) as ctx:
            student.full_clean()
        self.assertIn('email', ctx.exception.message_dict)
        self.assertIn('age', ctx.exception.message_dict)


class StudentFormTests(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name='Mathematics')

    def test_valid_form(self):
        form = StudentForm(
            data={
                'name': 'Charlie',
                'email': 'charlie@example.com',
                'age': 18,
                'department': self.department.pk,
            }
        )
        self.assertTrue(form.is_valid())

    def test_underage_form_shows_validation_error(self):
        form = StudentForm(
            data={
                'name': 'Dana',
                'email': 'dana@example.com',
                'age': 17,
                'department': self.department.pk,
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn('Student age must be at least 18.', form.errors['age'])

    def test_non_numeric_age_does_not_raise_key_error(self):
        form = StudentForm(
            data={
                'name': 'Eve',
                'email': 'eve@example.com',
                'age': 'abc',
                'department': self.department.pk,
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn('age', form.errors)


class StudentViewsTests(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name='Physics')

    def test_root_redirects_to_student_list(self):
        response = self.client.get('/')
        self.assertRedirects(response, reverse('student_list'))

    def test_student_list_empty_and_links(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No students found.')
        self.assertContains(response, f'href="{reverse("student_add")}"')
        self.assertContains(response, f'href="{reverse("department_add")}"')

    def test_student_add_shows_notice_only_when_no_departments(self):
        Department.objects.all().delete()
        empty_response = self.client.get(reverse('student_add'))
        self.assertContains(empty_response, 'No departments exist yet.')
        self.assertContains(
            empty_response,
            f'href="{reverse("department_add")}?next={reverse("student_add")}"',
        )

        Department.objects.create(name='Chemistry')
        non_empty_response = self.client.get(reverse('student_add'))
        self.assertNotContains(non_empty_response, 'No departments exist yet.')

    def test_department_create_and_safe_next_redirect(self):
        add_dept_url = reverse('department_add')
        student_add_url = reverse('student_add')

        get_response = self.client.get(f'{add_dept_url}?next={student_add_url}')
        self.assertEqual(get_response.status_code, 200)
        self.assertContains(get_response, f'href="{student_add_url}"')

        post_response = self.client.post(
            add_dept_url,
            data={'name': 'Biology', 'next': student_add_url},
        )
        self.assertRedirects(post_response, student_add_url)
        self.assertTrue(Department.objects.filter(name='Biology').exists())

        unsafe_response = self.client.post(
            add_dept_url,
            data={'name': 'History', 'next': 'https://evil.example.com/'},
        )
        self.assertRedirects(unsafe_response, reverse('student_list'))

    def test_student_create_and_detail_flow(self):
        get_response = self.client.get(reverse('student_add'))
        self.assertEqual(get_response.status_code, 200)
        self.assertContains(get_response, f'href="{reverse("student_list")}"')

        post_response = self.client.post(
            reverse('student_add'),
            data={
                'name': 'Frank',
                'email': 'frank@example.com',
                'age': 21,
                'department': self.department.pk,
            },
        )
        self.assertRedirects(post_response, reverse('student_list'))

        student = Student.objects.get(email='frank@example.com')
        list_response = self.client.get(reverse('student_list'))
        detail_url = reverse('student_detail', args=[student.pk])
        self.assertContains(list_response, f'href="{detail_url}"')

        detail_response = self.client.get(detail_url)
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'Frank')
        self.assertContains(detail_response, 'frank@example.com')
        self.assertContains(detail_response, 'Physics')
        self.assertContains(detail_response, f'href="{reverse("student_list")}"')
