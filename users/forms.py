from django import forms
from django.contrib.auth import authenticate

from .models import CustomUser, USER_NAME_MAX_LENGTH

ABOUT_TEXTAREA_ROWS = 4


class RegisterForm(forms.Form):
    name = forms.CharField(label='Имя', max_length=USER_NAME_MAX_LENGTH)
    surname = forms.CharField(label='Фамилия', max_length=USER_NAME_MAX_LENGTH)
    email = forms.EmailField(label='Email')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

    def clean_email(self):
        email = self.cleaned_data['email']
        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError('Пользователь с таким email уже существует.')
        return email

    def save(self):
        data = self.cleaned_data
        return CustomUser.objects.create_user(
            email=data['email'],
            password=data['password'],
            name=data['name'],
            surname=data['surname'],
        )


class LoginForm(forms.Form):
    email = forms.EmailField(label='Email')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

    def clean(self):
        data = super().clean()
        email = data.get('email')
        password = data.get('password')
        if email and password:
            user = authenticate(username=email, password=password)
            if not user:
                raise forms.ValidationError('Неверный email или пароль.')
            data['user'] = user
        return data


class EditProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['name', 'surname', 'avatar', 'about', 'phone', 'github_url']
        labels = {
            'name': 'Имя',
            'surname': 'Фамилия',
            'avatar': 'Аватар',
            'about': 'О себе',
            'phone': 'Телефон',
            'github_url': 'GitHub',
        }
        widgets = {
            'about': forms.Textarea(attrs={'rows': ABOUT_TEXTAREA_ROWS}),
        }
