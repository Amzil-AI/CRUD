from django import forms

from .models import Resource


class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        fields = ["name", "category", "quantity", "active"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "input"}),
            "category": forms.TextInput(attrs={"class": "input"}),
            "quantity": forms.NumberInput(attrs={"class": "input"}),
            "active": forms.CheckboxInput(attrs={"class": "check"}),
        }
