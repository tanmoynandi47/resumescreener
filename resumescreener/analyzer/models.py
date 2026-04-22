from django.db import models

class Resume(models.Model):
    file = models.FileField(upload_to='resumes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)


class JobDescription(models.Model):
    file = models.FileField(upload_to='jobs/', null=True, blank=True)
    text = models.TextField(null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)