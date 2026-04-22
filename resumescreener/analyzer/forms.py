from django import forms

class UploadForm(forms.Form):
    resume = forms.FileField()
    job_description_file = forms.FileField()