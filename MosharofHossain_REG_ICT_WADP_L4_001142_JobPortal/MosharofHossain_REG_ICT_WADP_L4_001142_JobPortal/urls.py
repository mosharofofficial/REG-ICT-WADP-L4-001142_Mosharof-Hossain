from jobapp.views import *
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', loginView, name='login' ),
    path('register/', registerView, name='register' ),
    path('logout/', logoutView, name='logout' ),
    path('', indexView, name='home'),
    path('profile/', profileView, name='profile'),
    path('recruiter-profile/', recruiterProfileView, name='recruiterProfile'),
    path('seeker-profile/', seekerProfileView, name='seekerProfile'),
    path('post-job/', postJobView, name='postJob'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
