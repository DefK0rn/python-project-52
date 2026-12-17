from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect


class UserPermissionMixin(LoginRequiredMixin, UserPassesTestMixin):
    permission_denied_message = "У вас нет прав для изменения"

    def test_func(self):
        return self.get_object() == self.request.user

    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            messages.error(
                self.request
                , "Вы не авторизованы! Пожалуйста, выполните вход."
            )
            return redirect("login")
        messages.error(self.request, self.permission_denied_message)
        return redirect("users_index")