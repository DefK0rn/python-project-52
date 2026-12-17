from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import ProtectedError
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import CustomLoginForm, CustomUserCreationForm, CustomUserUpdateForm
from .mixins import UserPermissionMixin


class UserListView(ListView):
    model = User
    template_name = "users/index.html"
    context_object_name = "users"


class UserCreateView(SuccessMessageMixin, CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = "users/form.html"
    success_url = reverse_lazy("login")
    success_message = "Пользователь успешно зарегистрирован"
    extra_context = {"title": "Регистрация", "button_text": "Зарегистрировать"}


class UserUpdateView(UserPermissionMixin, SuccessMessageMixin, UpdateView):
    model = User
    form_class = CustomUserUpdateForm
    template_name = "users/form.html"
    success_url = reverse_lazy("users_index")
    success_message = "Пользователь успешно изменен"
    extra_context = {"title": "Изменение пользователя", "button_text": "Изменить"}


class UserDeleteView(UserPermissionMixin, SuccessMessageMixin, DeleteView):
    model = User
    template_name = "users/delete.html"
    success_url = reverse_lazy("users_index")
    success_message = "Пользователь успешно удален"

    def post(self, request, *args, **kwargs):
        try:
            return super().post(request, *args, **kwargs)
        except ProtectedError:
            messages.error(
                request
                , "Невозможно удалить пользователя, потому что он используется"
            )
            return redirect("users_index")


class UserLoginView(SuccessMessageMixin, LoginView):
    form_class = CustomLoginForm
    template_name = "users/login.html"
    success_message = "Вы залогинены"


class UserLogoutView(LogoutView):
    def dispatch(self, request, *args, **kwargs):
        messages.info(request, "Вы разлогинены")
        return super().dispatch(request, *args, **kwargs)