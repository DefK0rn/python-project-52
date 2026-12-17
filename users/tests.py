from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class UserCRUDTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(
            username="user1", first_name="Ivan", last_name="Ivanov", password="123"
        )
        self.user2 = User.objects.create_user(
            username="user2", first_name="Petr", last_name="Petrov", password="123"
        )

    def test_users_list(self):
        response = self.client.get(reverse("users_index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "user1")

    def test_user_create(self):
        response = self.client.post(
            reverse("users_create"),
            {
                "first_name": "Anna",
                "last_name": "Sidorova",
                "username": "anna",
                "password1": "secret123",
                "password2": "secret123",
            },
        )
        self.assertRedirects(response, reverse("login"))
        self.assertTrue(User.objects.filter(username="anna").exists())

    def test_user_update_self(self):
        self.client.force_login(self.user1)
        response = self.client.post(
            reverse("users_update", args=[self.user1.id]),
            {
                "first_name": "IvanUpdated",
                "last_name": "Ivanov",
                "username": "user1",
                "password1": "newpass123",
                "password2": "newpass123",
            },
        )
        self.assertRedirects(response, reverse("users_index"))
        self.user1.refresh_from_db()
        self.assertEqual(self.user1.first_name, "IvanUpdated")

    def test_user_update_other_forbidden(self):
        self.client.force_login(self.user1)
        response = self.client.post(
            reverse("users_update", args=[self.user2.id]),
            {"first_name": "Hack", "last_name": "Hack", "username": "user2"},
        )
        self.assertRedirects(response, reverse("users_index"))
        self.user2.refresh_from_db()
        self.assertEqual(self.user2.first_name, "Petr")

    def test_user_delete_self(self):
        self.client.force_login(self.user1)
        response = self.client.post(reverse("users_delete", args=[self.user1.id]))
        self.assertRedirects(response, reverse("users_index"))
        self.assertFalse(User.objects.filter(id=self.user1.id).exists())