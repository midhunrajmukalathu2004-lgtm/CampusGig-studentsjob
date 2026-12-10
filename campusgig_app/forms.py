from django import forms
from django.utils import timezone
from .models import Tb_jobs


class JobForm(forms.ModelForm):

    class Meta:
        model = Tb_jobs

        fields = [
            'job_title',
            'job_description',
            'job_location',
            'job_type',
            'salary',
            'required_skills',
            'vacancies',
            'application_deadline',
            'status'
        ]

    def clean_vacancies(self):
        vacancies = self.cleaned_data['vacancies']

        if vacancies < 1:
            raise forms.ValidationError(
                "Vacancies must be at least 1."
            )

        return vacancies

    def clean_application_deadline(self):
        deadline = self.cleaned_data['application_deadline']

        if deadline < timezone.localdate():
            raise forms.ValidationError(
                "Deadline cannot be in the past."
            )

        return deadline