from django.db import models
from django.contrib.auth.models import AbstractUser



class CustomUserModel(AbstractUser):
    user_type = models.CharField(max_length=100, choices=[
        ("Recruiter", "Recruiter"),
        ("Jobseeker", "Jobseeker")
    ])
    display_name = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class RecruiterModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE, null=True)
    company_name = models.CharField(max_length=200,null=True)
    company_location = models.TextField(max_length=200,null=True)


class JobseekerModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE, null=True)
    skills = models.CharField(max_length=200,null=True)
    resume = models.FileField(upload_to='media/resume', null=True)

class JobPostModel(models.Model):
    user = models.ForeignKey(RecruiterModel, on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=150, null=True)
    number_of_openings = models.CharField(max_length=150, null=True)
    catagory = models.CharField(max_length=150, null=True)
    job_description = models.TextField(null=True)
    skills = models.CharField(max_length=5000, null=True)


class ApplyJobModel(models.Model):
    seeker = models.ForeignKey(JobseekerModel,on_delete=models.CASCADE, null=True)
    job = models.ForeignKey(JobPostModel,on_delete=models.CASCADE,null=True)