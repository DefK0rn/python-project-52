from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import ProtectedError
from django.shortcuts import redirect


class CustomLoginRequiredMixin(LoginRequiredMixin):
    login_url = "login"
    auth_error_message = "Вы не авторизованы! Пожалуйста, выполните вход."

    def handle_no_permission(self):
        messages.error(self.request, self.auth_error_message)
        return redirect(self.login_url)


class ProtectedDeleteMixin:
    protected_message = "Невозможно удалить объект, так как он используется"
    protected_redirect_url = "index"

    def post(self, request, *args, **kwargs):
        try:
            return super().post(request, *args, **kwargs)
        except ProtectedError:
            messages.error(request, self.protected_message)
            return redirect(self.protected_redirect_url)
