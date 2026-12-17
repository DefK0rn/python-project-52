from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Status


class StatusCRUDTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="123")
        self.status = Status.objects.create(name="В работе")

    def test_statuses_list_requires_login(self):
        response = self.client.get(reverse("statuses_index"))
        self.assertRedirects(response, reverse("login"))

    def test_statuses_list_authenticated(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("statuses_index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "В работе")

    def test_status_create(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("statuses_create"),
            {"name": "Завершен"},
        )
        self.assertRedirects(response, reverse("statuses_index"))
        self.assertTrue(Status.objects.filter(name="Завершен").exists())

    def test_status_update(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("statuses_update", args=[self.status.id]),
            {"name": "На проверке"},
        )
        self.assertRedirects(response, reverse("statuses_index"))
        self.status.refresh_from_db()
        self.assertEqual(self.status.name, "На проверке")

    def test_status_delete(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("statuses_delete", args=[self.status.id]))
        self.assertRedirects(response, reverse("statuses_index"))
        self.assertFalse(Status.objects.filter(id=self.status.id).exists())