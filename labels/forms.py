from django import forms

from .models import Label


class LabelForm(forms.ModelForm):
    class Meta:
        model = Label
        fields = ["name"]
        labels = {"name": "Имя"}
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": """
                        w-full 
                        rounded-md 
                        border-gray-300 
                        shadow-sm 
                        focus:border-blue-500 
                        focus:ring-blue-500
                        """,
                    "placeholder": "Имя",
                }
            )
        }