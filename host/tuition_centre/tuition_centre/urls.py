"""
URL configuration for tuition_centre project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from app1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.profile),
    path('about',views.about),
    path('contact',views.contact),
    path('course',views.course),
    path('detail',views.detail),
    path('feature',views.feature),
    path('signin',views.signin),
    path('signup',views.signup),
    path('signout',views.signout),
    path('updp',views.updp),
    path('updps',views.updps),
    path('uploadt',views.uploadt),
    path('uploads',views.uploads),
    path('tutor_req',views.trequest),
    path('update',views.update),
    path('delete',views.delete),
    path('student_req',views.srequest),
    path('supdate',views.supdate),
    path('sdelete',views.sdelete),
    path('team',views.team),
    path('testimonial',views.testimonial),
    path('c1',views.c1),
    path('c2',views.c2),
    path('c3',views.c3),
    path('c4',views.c4),
    path('c5',views.c5),
    path('c6',views.c6),
    path('c7',views.c7),


]

if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)