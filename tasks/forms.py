from django import forms
from django.contrib.auth.models import User

from .models import Task


class UserFullNameChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        return obj.get_full_name() or obj.username


class TaskForm(forms.ModelForm):
    executor = UserFullNameChoiceField(
        queryset=User.objects.all(),
        required=False,
        label="Исполнитель",
    )

    class Meta:
        model = Task
        fields = ["name", "description", "status", "executor", "labels"]
        labels = {
            "name": "Имя",
            "description": "Описание",
            "status": "Статус",
            "executor": "Исполнитель",
            "labels": "Метки",
        }
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Имя"}),
            "description": forms.Textarea(attrs={"placeholder": "Описание", "rows": 4}),
            "labels": forms.SelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update(
                {"class": """
                    w-full 
                    rounded-md 
                    border-gray-300 
                    shadow-sm 
                    focus:border-blue-500 
                    focus:ring-blue-500
                    """
                }
            )