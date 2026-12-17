from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class CustomUserCreationForm(UserCreationForm):
    first_name = forms.CharField(label="Имя", max_length=150, required=True)
    last_name = forms.CharField(label="Фамилия", max_length=150, required=True)
    username = forms.CharField(
        label="Имя пользователя",
        max_length=150,
        required=True,
        help_text=(
            "Обязательное поле. Не более 150 символов. "
            "Только буквы, цифры и символы @/./+/-/_."
        ),
    )

    class Meta:
        model = User
        fields = ("first_name", "last_name", "username")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].label = "Пароль"
        
        self.fields["password1"].help_text = (
            "Ваш пароль должен содержать как минимум 3 символа."
        )
        
        self.fields["password2"].label = "Подтверждение пароля"
        
        self.fields["password2"].help_text = (
            "Для подтверждения введите, пожалуйста, пароль ещё раз."
        )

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


class CustomUserUpdateForm(CustomUserCreationForm):
    def clean_username(self):
        username = self.cleaned_data.get("username")
        if User.objects.filter(username=username).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Пользователь с таким именем уже существует.")
        return username


class CustomLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "Имя пользователя"
        self.fields["password"].label = "Пароль"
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