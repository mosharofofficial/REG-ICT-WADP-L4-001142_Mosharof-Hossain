from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *


def registerView(request):
    if request.method == "POST":
        user_type=request.POST.get('user_type') 
        display_name=request.POST.get('display_name') 
        email=request.POST.get('email') 
        username=request.POST.get('username') 
        password=request.POST.get('password') 
        password2=request.POST.get('password2') 

        user_exists = CustomUserModel.objects.filter(username=username).exists()
        email_exists = CustomUserModel.objects.filter(email=email).exists()

        if user_exists or email_exists:
            return redirect('register')
        
        if password==password2:
            CustomUserModel.objects.create_user(
                user_type=user_type,
                display_name=display_name,
                email=email,
                username=username,
                password=password, 
            )   
            return redirect('login') 
    return render(request, 'register.html')

def loginView(request):
    if request.method == "POST":
        username=request.POST.get('username') 
        password=request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user: 
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')

def logoutView(request):
    logout(request)
    return redirect('login')



@login_required
def indexView(request):
    return render(request, 'index.html')


@login_required
def profileView(request):
    user_type = request.user.user_type
    print("eije: ", user_type)
    if user_type  == "Recruiter":
        return redirect('recruiterProfile')
    else:
        return redirect('seekerProfile')


@login_required
def recruiterProfileView(request):
    recruiter_exists = RecruiterModel.objects.filter(user=request.user).exists()
    data = False
    if recruiter_exists:
        data = RecruiterModel.objects.get(user = request.user)
    if request.method == 'POST':
        form = RecruiterForm(request.POST)
        if form.is_valid():
            form_data = form.save(commit=False)
            form_data.user = request.user
            form_data.save()
            return redirect('profile')
    else:
        form = RecruiterForm()
    return render(request, 'recruiterProfileForm.html', {"form": form, 'data': data})

@login_required
def seekerProfileView(request):
    recruiter_exists = JobseekerModel.objects.filter(user=request.user).exists()
    data = False
    if recruiter_exists:
     data = JobseekerModel.objects.get(user = request.user)
    if request.method == 'POST':
        form = JobseekerForm(request.POST, request.FILES)
        if form.is_valid():
            form_data = form.save(commit=False)
            form_data.user = request.user
            form_data.save()
            return redirect('profile')
    else:
        form = JobseekerForm()
    return render(request, 'seekerProfileForm.html', {"form": form, 'data': data})
    
        
@login_required
def postJobView(request):
     
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            form_data = form.save(commit=False)
            form_data.user = RecruiterModel.objects.get(user = request.user)
            form_data.save()
            return redirect('home')
    else:
        form = JobPostForm()
    return render(request, 'seekerProfileForm.html', {"form": form  })


    @login_required
    def allJobsView(request):
        pass