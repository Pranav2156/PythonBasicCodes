from django import forms
from .models import Department, Student


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name']


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

    def clean_age(self):
        age = self.cleaned_data.get('age')

        if age is not None and age < 18:
            raise forms.ValidationError(
                "Student age must be at least 18."
            )

        return age