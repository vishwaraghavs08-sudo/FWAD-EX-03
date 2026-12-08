from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentCrudTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            name="Arun",
            register_number=101,
            department="CSE",
            email="arun@college.edu",
        )

    def test_read_student_list(self):
        response = self.client.get(reverse("student_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Arun")
        self.assertContains(response, "101")

    def test_create_student(self):
        response = self.client.post(
            reverse("add_student"),
            {
                "name": "Priya",
                "register_number": 102,
                "department": "IT",
                "email": "priya@college.edu",
            },
        )
        self.assertRedirects(response, reverse("student_list"))
        self.assertTrue(Student.objects.filter(register_number=102).exists())

    def test_update_student(self):
        response = self.client.post(
            reverse("update_student", args=[self.student.id]),
            {
                "name": "Arun Kumar",
                "register_number": 101,
                "department": "AI&DS",
                "email": "arun.kumar@college.edu",
            },
        )
        self.assertRedirects(response, reverse("student_list"))
        self.student.refresh_from_db()
        self.assertEqual(self.student.name, "Arun Kumar")
        self.assertEqual(self.student.department, "AI&DS")

    def test_delete_student(self):
        response = self.client.post(reverse("delete_student", args=[self.student.id]))
        self.assertRedirects(response, reverse("student_list"))
        self.assertFalse(Student.objects.filter(id=self.student.id).exists())
