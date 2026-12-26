from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import ContactMessage


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(label='نام', max_length=150)
    last_name = forms.CharField(label='نام خانوادگی', max_length=150)
    email = forms.EmailField(label='ایمیل', max_length=254)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')
        error_messages = {'username': {'unique': 'کاربری با این نام کاربری قبلاً ثبت شده است.'}}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'نام کاربری'
        self.fields['password1'].label = 'رمز عبور'
        self.fields['password2'].label = 'تکرار رمز عبور'

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('این ایمیل قبلاً ثبت شده است.')
        return email


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ('firstname', 'lastname', 'email', 'phone', 'message')
