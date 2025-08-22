from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User
from django import forms
from login_app.models import UserProfile

class SignUpForms(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')



class UserProfileChange(UserChangeForm):
    class Meta:
        model = User
        fields = ("username", 'email', 'first_name', 'last_name', 'password')


class UserProfilePic(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ('profile_pic',)
        

    