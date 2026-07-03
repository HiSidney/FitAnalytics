from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Profile


class RegisterForm(UserCreationForm):

    username = forms.CharField(
        label="Usuário",
        max_length=150,
    )

    email = forms.EmailField(
        label="E-mail",
    )

    password1 = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput,
    )

    password2 = forms.CharField(
        label="Confirmar senha",
        widget=forms.PasswordInput,
    )

    class Meta:
        model = User

        fields = (
            "username",
            "email",
            "password1",
            "password2",
        )

    def save(self, commit=True):

        user = super().save(commit=False)

        user.email = self.cleaned_data["email"]

        if commit:
            user.save()

        return user


class LoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Digite seu usuário",
        })

        self.fields["password"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Digite sua senha",
        })


class ProfileForm(forms.ModelForm):
    
    class Meta:
        model = Profile

        fields = (
            "birth_date",
            "sex",
            "height",
            "activity_level",
        )

        widgets = {
            "birth_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),
            "sex": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "height": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Ex.: 1.75",
                }
            ),
            "activity_level": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }