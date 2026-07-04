from django import forms
from .models import Violation

class ViolationForm(forms.ModelForm):
    class Meta:
        model = Violation
        fields = ['image']