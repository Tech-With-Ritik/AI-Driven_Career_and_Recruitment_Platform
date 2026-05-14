from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("recruiter", "Recruiter"),
        ("seeker", "Job Seeker"),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

class CandidateProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='candidate_profile')
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    skills = models.TextField(blank=True, null=True, help_text="Comma-separated skills (e.g. Python, Django, React)")
    experience = models.TextField(blank=True, null=True, help_text="Details about your work experience")
    education = models.TextField(blank=True, null=True, help_text="Details about your education")

    def __str__(self):
        return f"{self.user.username}'s Profile"