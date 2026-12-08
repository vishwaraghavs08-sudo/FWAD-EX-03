from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "register_number", "department", "email"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Enter full name"}),
            "register_number": forms.NumberInput(attrs={"placeholder": "e.g. 101"}),
            "department": forms.TextInput(attrs={"placeholder": "e.g. CSE, IT, ECE"}),
            "email": forms.EmailInput(attrs={"placeholder": "e.g. student@college.edu"}),
        }
