from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

class CheckoutForm(forms.Form):
    full_name = forms.CharField(label='পূর্ণ নাম')
    phone = forms.CharField(label='মোবাইল')
    address = forms.CharField(label='ঠিকানা', widget=forms.Textarea(attrs={'rows': 3}))


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="নাম")
    email = forms.EmailField(label="ইমেইল")
    message = forms.CharField(widget=forms.Textarea, label="বার্তা")

