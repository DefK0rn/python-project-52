from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from task_manager.mixins import CustomLoginRequiredMixin

from .forms import LabelForm
from .models import Label


class LabelListView(CustomLoginRequiredMixin, ListView):
    model = Label
    template_name = "labels/index.html"
    context_object_name = "labels"


class LabelCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Label
    form_class = LabelForm
    template_name = "labels/form.html"
    success_url = reverse_lazy("labels_index")
    success_message = "Метка успешно создана"
    extra_context = {"title": "Создать метку", "button_text": "Создать"}


class LabelUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Label
    form_class = LabelForm
    template_name = "labels/form.html"
    success_url = reverse_lazy("labels_index")
    success_message = "Метка успешно изменена"
    extra_context = {"title": "Изменение метки", "button_text": "Изменить"}


class LabelDeleteView(CustomLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Label
    template_name = "labels/delete.html"
    success_url = reverse_lazy("labels_index")
    success_message = "Метка успешно удалена"

    def post(self, request, *args, **kwargs):
        if self.get_object().tasks.exists():
            messages.error(
                request,
                "Невозможно удалить метку, потому что она используется",
            )
            return redirect("labels_index")
        return super().post(request, *args, **kwargs)
