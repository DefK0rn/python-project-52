from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from statuses.models import Status
from tasks.models import Task

from .models import Label


class LabelCRUDTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="123")
        self.label = Label.objects.create(name="Баг")
        self.status = Status.objects.create(name="В работе")

    def test_labels_list_requires_login(self):
        response = self.client.get(reverse("labels_index"))
        self.assertRedirects(response, reverse("login"))

    def test_labels_list_authenticated(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("labels_index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Баг")

    def test_label_create(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("labels_create"),
            {"name": "Фича"},
        )
        self.assertRedirects(response, reverse("labels_index"))
        self.assertTrue(Label.objects.filter(name="Фича").exists())

    def test_label_update(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("labels_update", args=[self.label.id]),
            {"name": "Срочно"},
        )
        self.assertRedirects(response, reverse("labels_index"))
        self.label.refresh_from_db()
        self.assertEqual(self.label.name, "Срочно")

    def test_label_delete_unused(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("labels_delete", args=[self.label.id]))
        self.assertRedirects(response, reverse("labels_index"))
        self.assertFalse(Label.objects.filter(id=self.label.id).exists())

    def test_label_delete_used_in_task_forbidden(self):
        task = Task.objects.create(
            name="Задача с меткой",
            status=self.status,
            author=self.user,
        )
        task.labels.add(self.label)

        self.client.force_login(self.user)
        response = self.client.post(reverse("labels_delete", args=[self.label.id]))
        self.assertRedirects(response, reverse("labels_index"))
        self.assertTrue(Label.objects.filter(id=self.label.id).exists())