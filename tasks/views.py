from django.contrib import messages
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)
from django_filters.views import FilterView

from task_manager.mixins import CustomLoginRequiredMixin

from .filters import TaskFilter
from .forms import TaskForm
from .models import Task


class TaskAuthorRequiredMixin(CustomLoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.get_object().author == self.request.user

    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        messages.error(self.request, "Задачу может удалить только ее автор")
        return redirect("tasks_index")


class TaskListView(CustomLoginRequiredMixin, FilterView):
    model = Task
    queryset = Task.objects.select_related("status", "author", "executor")
    filterset_class = TaskFilter
    template_name = "tasks/index.html"
    context_object_name = "tasks"


class TaskDetailView(CustomLoginRequiredMixin, DetailView):
    model = Task
    template_name = "tasks/detail.html"
    context_object_name = "task"


class TaskCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/form.html"
    success_url = reverse_lazy("tasks_index")
    success_message = "Задача успешно создана"
    extra_context = {"title": "Создать задачу", "button_text": "Создать"}

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class TaskUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/form.html"
    success_url = reverse_lazy("tasks_index")
    success_message = "Задача успешно изменена"
    extra_context = {"title": "Изменение задачи", "button_text": "Изменить"}


class TaskDeleteView(TaskAuthorRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Task
    template_name = "tasks/delete.html"
    success_url = reverse_lazy("tasks_index")
    success_message = "Задача успешно удалена"
