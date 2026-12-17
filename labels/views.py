from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import LabelForm
from .models import Label


class LabelLoginRequiredMixin(LoginRequiredMixin):
    def handle_no_permission(self):
        messages.error(self.request, "Вы не авторизованы! Пожалуйста, выполните вход.")
        return redirect("login")


class LabelListView(LabelLoginRequiredMixin, ListView):
    model = Label
    template_name = "labels/index.html"
    context_object_name = "labels"


class LabelCreateView(LabelLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Label
    form_class = LabelForm
    template_name = "labels/form.html"
    success_url = reverse_lazy("labels_index")
    success_message = "Метка успешно создана"
    extra_context = {"title": "Создать метку", "button_text": "Создать"}


class LabelUpdateView(LabelLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Label
    form_class = LabelForm
    template_name = "labels/form.html"
    success_url = reverse_lazy("labels_index")
    success_message = "Метка успешно изменена"
    extra_context = {"title": "Изменение метки", "button_text": "Изменить"}


class LabelDeleteView(LabelLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Label
    template_name = "labels/delete.html"
    success_url = reverse_lazy("labels_index")
    success_message = "Метка успешно удалена"

    def post(self, request, *args, **kwargs):
        if self.get_object().tasks.exists():
            messages.error(
                request
                , "Невозможно удалить метку, потому что она используется"
            )
            return redirect("labels_index")
        return super().post(request, *args, **kwargs)