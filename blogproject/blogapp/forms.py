from django.contrib.auth.models import User
from django import forms
from blogapp.models import Blog

class UserRegisterForm(forms.ModelForm):
    class Meta:
        model=User
        fields=["username","email","password"]

class UserLoginForm(forms.Form):
    username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
    options=(
        ('Reader','Reader'),
        ('Writer','Writer'),
    )
    usertype=forms.ChoiceField(choices=options,widget=forms.Select(attrs={'class':'form-control'}))


class BlogCreateForm(forms.ModelForm):
    class Meta:
        model=Blog
        fields=['title','content','image']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control','placeholder':"enter Title"}),
            'content':forms.Textarea(attrs={'class':'form-control','placeholder':"enter Content"}),
            'image':forms.ClearableFileInput(attrs={'class':'form-control'}),
        }