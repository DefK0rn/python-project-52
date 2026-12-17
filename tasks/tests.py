from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from labels.models import Label
from statuses.models import Status

from .models import Task


class TaskCRUDTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(
            username="author", first_name="Ivan", last_name="Ivanov", password="123"
        )
        self.other_user = User.objects.create_user(
            username="other", first_name="Petr", last_name="Petrov", password="123"
        )
        self.status = Status.objects.create(name="В работе")
        self.task = Task.objects.create(
            name="Тестовая задача",
            description="Описание задачи",
            status=self.status,
            author=self.author,
            executor=self.other_user,
        )

    def test_tasks_list_requires_login(self):
        response = self.client.get(reverse("tasks_index"))
        self.assertRedirects(response, reverse("login"))

    def test_task_detail(self):
        self.client.force_login(self.author)
        response = self.client.get(reverse("tasks_detail", args=[self.task.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Тестовая задача")
        self.assertContains(response, "Описание задачи")

    def test_task_create(self):
        self.client.force_login(self.author)
        response = self.client.post(
            reverse("tasks_create"),
            {
                "name": "Новая задача",
                "description": "Текст",
                "status": self.status.id,
                "executor": self.other_user.id,
            },
        )
        self.assertRedirects(response, reverse("tasks_index"))
        new_task = Task.objects.get(name="Новая задача")
        self.assertEqual(new_task.author, self.author)

    def test_task_update(self):
        self.client.force_login(self.other_user)
        response = self.client.post(
            reverse("tasks_update", args=[self.task.id]),
            {
                "name": "Обновленная задача",
                "description": "Новое описание",
                "status": self.status.id,
                "executor": self.author.id,
            },
        )
        self.assertRedirects(response, reverse("tasks_index"))
        self.task.refresh_from_db()
        self.assertEqual(self.task.name, "Обновленная задача")

    def test_task_delete_by_non_author_forbidden(self):
        self.client.force_login(self.other_user)
        response = self.client.post(reverse("tasks_delete", args=[self.task.id]))
        self.assertRedirects(response, reverse("tasks_index"))
        self.assertTrue(Task.objects.filter(id=self.task.id).exists())

    def test_task_delete_by_author(self):
        self.client.force_login(self.author)
        response = self.client.post(reverse("tasks_delete", args=[self.task.id]))
        self.assertRedirects(response, reverse("tasks_index"))
        self.assertFalse(Task.objects.filter(id=self.task.id).exists())


class TaskFilterTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(
            username="user1", password="123"
        )
        self.user2 = User.objects.create_user(
            username="user2", password="123"
        )
        self.status1 = Status.objects.create(name="В работе")
        self.status2 = Status.objects.create(name="Завершен")
        self.label1 = Label.objects.create(name="Баг")
        self.label2 = Label.objects.create(name="Фича")

        self.task1 = Task.objects.create(
            name="Задача 1",
            status=self.status1,
            author=self.user1,
            executor=self.user2,
        )
        self.task1.labels.add(self.label1)

        self.task2 = Task.objects.create(
            name="Задача 2",
            status=self.status2,
            author=self.user2,
            executor=self.user1,
        )
        self.task2.labels.add(self.label2)

    def test_filter_by_status(self):
        self.client.force_login(self.user1)
        response = self.client.get(reverse("tasks_index"), {"status": self.status1.id})
        self.assertContains(response, "Задача 1")
        self.assertNotContains(response, "Задача 2")

    def test_filter_by_executor(self):
        self.client.force_login(self.user1)
        response = self.client.get(reverse("tasks_index"), {"executor": self.user1.id})
        self.assertContains(response, "Задача 2")
        self.assertNotContains(response, "Задача 1")

    def test_filter_by_label(self):
        self.client.force_login(self.user1)
        response = self.client.get(reverse("tasks_index"), {"labels": self.label1.id})
        self.assertContains(response, "Задача 1")
        self.assertNotContains(response, "Задача 2")

    def test_filter_self_tasks(self):
        self.client.force_login(self.user1)
        response = self.client.get(reverse("tasks_index"), {"self_tasks": "on"})
        self.assertContains(response, "Задача 1")
        self.assertNotContains(response, "Задача 2")