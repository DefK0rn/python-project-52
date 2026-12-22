from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from task_manager.mixins import CustomLoginRequiredMixin, ProtectedDeleteMixin

from .forms import StatusForm
from .models import Status


class StatusListView(CustomLoginRequiredMixin, ListView):
    model = Status
    template_name = "statuses/index.html"
    context_object_name = "statuses"


class StatusCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Status
    form_class = StatusForm
    template_name = "statuses/form.html"
    success_url = reverse_lazy("statuses_index")
    success_message = "Статус успешно создан"
    extra_context = {"title": "Создать статус", "button_text": "Создать"}


class StatusUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Status
    form_class = StatusForm
    template_name = "statuses/form.html"
    success_url = reverse_lazy("statuses_index")
    success_message = "Статус успешно изменен"
    extra_context = {"title": "Изменение статуса", "button_text": "Изменить"}


class StatusDeleteView(
    CustomLoginRequiredMixin,
    ProtectedDeleteMixin,
    SuccessMessageMixin,
    DeleteView,
):
    model = Status
    template_name = "statuses/delete.html"
    success_url = reverse_lazy("statuses_index")
    success_message = "Статус успешно удален"
    protected_message = "Невозможно удалить статус, потому что он используется"
    protected_redirect_url = "statuses_index"
