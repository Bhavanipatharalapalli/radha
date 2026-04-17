from django import forms
from .models import krishna
class madan(forms.ModelForm):
    class Meta:
        model=krishna
        fields='__all__'

