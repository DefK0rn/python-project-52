import django_filters
from django import forms
from django.contrib.auth.models import User

from labels.models import Label
from statuses.models import Status

from .models import Task


class UserFullNameChoiceFilter(django_filters.ModelChoiceFilter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.field.label_from_instance = lambda obj: obj.get_full_name() or obj.username


class TaskFilter(django_filters.FilterSet):
    status = django_filters.ModelChoiceFilter(
        queryset=Status.objects.all(),
        label="Статус",
        empty_label="Не выбрано",
        widget=forms.Select(
            attrs={"class": """
                    rounded-md 
                    border-gray-300 
                    shadow-sm 
                    focus:border-blue-500 
                    focus:ring-blue-500 
                    text-sm
                    """
                }
        ),
    )
    executor = UserFullNameChoiceFilter(
        queryset=User.objects.all(),
        label="Исполнитель",
        empty_label="Не выбрано",
        widget=forms.Select(
            attrs={"class": """
                    rounded-md 
                    border-gray-300 
                    shadow-sm 
                    focus:border-blue-500 
                    focus:ring-blue-500 
                    text-sm
                    """
                }
        ),
    )
    labels = django_filters.ModelChoiceFilter(
        queryset=Label.objects.all(),
        label="Метка",
        empty_label="Не выбрано",
        widget=forms.Select(
            attrs={"class": """
                    rounded-md 
                    border-gray-300 
                    shadow-sm 
                    focus:border-blue-500 
                    focus:ring-blue-500 
                    text-sm
                    """
                }
        ),
    )
    self_tasks = django_filters.BooleanFilter(
        method="filter_self_tasks",
        label="Только свои задачи",
        widget=forms.CheckboxInput(
            attrs={
                "class": """
                    rounded 
                    border-gray-300 
                    text-blue-600 
                    shadow-sm 
                    focus:ring-blue-500
                    """
                }
        ),
    )

    def filter_self_tasks(self, queryset, name, value):
        if value and self.request and self.request.user.is_authenticated:
            return queryset.filter(author=self.request.user)
        return queryset

    class Meta:
        model = Task
        fields = ["status", "executor", "labels", "self_tasks"]