from django import forms
import re
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields =['username','first_name','last_name',
                 'password1','password2','email']

    def __init__(self, *args, **kwargs):
        super(UserCreationForm,self).__init__(*args, **kwargs)

        for fieldname in ['username','password1','password2']:
            self.fields[fieldname].help_text = None

class CustomRegistrationForm(forms.ModelForm):
    password1 = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username','first_name','last_name',
                  'password1','confirm_password','email']
        
    def clean(self):
        email = self.cleaned_data.get('email')
        email_exists = User.objects.filter('email').exists()

        if email_exists:
            raise forms.ValidationError('Email has already exists')
        
        return email
    
    # field Error
    def clean_password1(self):
        password1 = self.cleaned_data.get('password1')
        errors = []

        if len(password1)<8:
            errors.append('Password must be at least 8 character long')
        if re.fullmatch(r'[A-Za-z0-9@#$%^&+=]', password1):
            errors.append('required charcter not filled')

        if errors:
            raise forms.ValidationError(errors)
        
        return password1
    # no field error
    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        confirm_password = cleaned_data.get('confirm_password')

        if password1 and confirm_password and password1 != confirm_password:
            raise forms.ValidationError("Password do not match")
        
        return cleaned_data
