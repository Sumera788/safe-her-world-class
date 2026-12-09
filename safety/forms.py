from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile,TrustedContact,IncidentReport
class SignUpForm(UserCreationForm):
 email=forms.EmailField(required=True)
 class Meta: model=User; fields=("username","email","password1","password2")
 def save(self,commit=True):
  user=super().save(commit=False); user.email=self.cleaned_data["email"]
  if commit: user.save(); UserProfile.objects.get_or_create(user=user)
  return user
class ProfileForm(forms.ModelForm):
 class Meta: model=UserProfile; fields=("phone","city","emergency_message","location_sharing_enabled")
class ContactForm(forms.ModelForm):
 class Meta: model=TrustedContact; fields=("name","phone","email","relationship","priority","notify_email")
 widgets={"priority":forms.NumberInput(attrs={"min":1,"max":10})}
class ReportForm(forms.ModelForm):
 class Meta: model=IncidentReport; fields=("category","description","location_text")
 widgets={"description":forms.Textarea(attrs={"rows":5})}
class SOSForm(forms.Form):
 message=forms.CharField(max_length=250,widget=forms.Textarea(attrs={"rows":3}))
 latitude=forms.DecimalField(required=False,max_digits=10,decimal_places=7)
 longitude=forms.DecimalField(required=False,max_digits=10,decimal_places=7)
