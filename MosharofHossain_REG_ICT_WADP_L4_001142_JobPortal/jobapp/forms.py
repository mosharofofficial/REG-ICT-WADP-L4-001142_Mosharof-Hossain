from django import forms
from .models import *

 
class RecruiterForm(forms.ModelForm):
    class Meta:
        model = RecruiterModel
        fields = "__all__"
        exclude = ['user']
        
class JobseekerForm(forms.ModelForm):
    class Meta: 
        model = JobseekerModel
        fields = "__all__"
        exclude = ['user']
        
class JobPostForm(forms.ModelForm):
    class Meta: 
        model = JobPostModel
        fields = "__all__"
        exclude = ['user']
        


        
        

        