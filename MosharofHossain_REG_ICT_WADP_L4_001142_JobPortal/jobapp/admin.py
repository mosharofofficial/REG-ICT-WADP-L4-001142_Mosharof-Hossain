from django.contrib import admin
from .models import *



admin.site.register([CustomUserModel,RecruiterModel,JobPostModel,JobseekerModel,ApplyJobModel])


