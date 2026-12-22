from django.contrib import messages
from django.contrib.auth.mixins import UserPassesTestMixin
from django.shortcuts import redirect

from task_manager.mixins import CustomLoginRequiredMixin


class UserPermissionMixin(CustomLoginRequiredMixin, UserPassesTestMixin):
    permission_denied_message = "У вас нет прав для изменения"

    def test_func(self):
        return self.get_object() == self.request.user

    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        messages.error(self.request, self.permission_denied_message)
        return redirect("users_index")
