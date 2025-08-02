from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *

# Create your views here.
# def show(request):
#     return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def course(request):
    return render(request,'course.html')

def feature(request):
    return render(request,'feature.html')

def team(request):
    return render(request,'team.html')

def testimonial(request):
    return render(request,'testimonial.html')
# def signin(request):
#     return render(request, 'signin.html')

def signup(request):
    if request.method == "POST":
        a = request.POST['n1']
        b = request.POST['n2']
        c = request.POST['n3']
        d = request.POST['n4']
        e = request.POST['n5']
        f = request.POST['n6']
        d1 = register.objects.filter(username=d)
        if list(d1) == []:
            data = register.objects.create(name=a,phone=b,email=c,username=d,password=e,purpose=f)
            data.save()
            if f == 'Tutor':
                data1 = login.objects.create(username=d, password=e, status=1)
                data1.save()
            elif f == 'Student':
                data1 = login.objects.create(username=d, password=e, status=2)
                data1.save()
        else:
            return HttpResponse("Username already exists")
    return render(request, 'signin.html')


def profile(request):
    if 's_id' in request.session: #session check
        u = request.session['s_id']
        d = register.objects.get(username=u)
        return render(request, 'student.html',{'d':d})
    elif 'a_id' in request.session:
        return render(request, 'admin.html')
    elif 't_id' in request.session:
        return render(request, 'tutor.html')
    else:
        return render(request,'index.html')

def signin(request):
    if request.method == "POST":
        u = request.POST['u']
        p = request.POST['p']
        if u == 'admin' and p == 'admin123':
            request.session['a_id'] = u
            return redirect(profile)
        else:
            try:
                d = login.objects.get(username=u)
                if d.password == p:
                    if d.status == 1:
                        request.session['t_id'] = u
                        return redirect(profile)
                    elif d.status == 2:
                        request.session['s_id'] = u
                        return redirect(profile)
                else:
                    return HttpResponse("Password Incorrect")
            except Exception:
                return HttpResponse("Username incorrect")
    else:
        return render(request, 'signin.html')

def signout(request):
    if 's_id' in request.session or 'a_id' in request.session or 't_id' in request.session :
        request.session.flush()
        return redirect(profile)

def updp(request):
    if request.method == "POST":
        a1 = request.POST['a1']
        a2 = request.POST['a2']
        a3 = request.POST['a3']
        a4 = request.POST['a4']
        a5 = request.POST['a5']
        a6 = request.POST['a6']
        a7 = request.POST['a7']
        d = register.objects.filter(username=a1)
        d1 = login.objects.filter(username=a1)
        d.update(name=a2,phone=a3,email=a4,username=a5,password=a6,purpose=a7)
        d1.update(username=a5, password=a6)
        return redirect(signin)
    else:
        u = request.session['t_id']
        d = register.objects.get(username=u)
        return render(request, 'update.html',{'d':d})

def updps(request):
    if request.method == "POST":
        a1 = request.POST['a1']
        a2 = request.POST['a2']
        a3 = request.POST['a3']
        a4 = request.POST['a4']
        a5 = request.POST['a5']
        a6 = request.POST['a6']
        a7 = request.POST['a7']
        d = register.objects.filter(username=a1)
        d1 = login.objects.filter(username=a1)
        d.update(name=a2,phone=a3,email=a4,username=a5,password=a6,purpose=a7)
        d1.update(username=a5, password=a6)
        return redirect(signin)
    else:
        u = request.session['s_id']
        d = register.objects.get(username=u)
        return render(request, 'update.html',{'d':d})

def uploadt(request):
    if request.method == 'POST':
        n = request.POST['n1']
        a = request.POST['a1']
        b = request.FILES['a2']
        c = request.FILES['a3']
        d = request.FILES['a4']
        z = tdocs.objects.filter(username=a)
        if list(z) == []:
            data = tdocs.objects.create(name=n,username=a, photo=b,cv=c,quali=d,action='pending')
            data.save()
            return render(request, 'tutor.html')
            alert("Your documents are now pending for approval!")
        else:
            # d = tdocs.objects.filter(username=a)
            # d.update(photo=b,cv=c,quali=d)
            return redirect(profile)
    else:
        return render(request, 'uploadtutor.html',)
#admin view request of tutors
def trequest(request):
    if request.method == 'GET':
         d = tdocs.objects.filter(action='pending')
         return render(request,'trequest.html',{'r':d})
    else:
        return render(request,'trequest.html')
#admin reject
def delete(request):
    if request.method=='POST':
        a = request.POST['b2']
        d = tdocs.objects.filter(username=a)
        d.delete()
        return redirect(profile)
    else:
        return render(request,'trequest.html')
#admin confirm
def update(request):
    if request.method == 'POST':
        a = request.POST['b1']
        d = tdocs.objects.filter(username=a)
        d.update(action='confirm')
        return redirect(profile)
    else:
        return render(request,'trequest.html')

def uploads(request):
    if request.method == 'POST':
        n = request.POST['n1']
        a = request.POST['a1']
        b = request.FILES['a2']
        c = request.FILES['a3']
        z = sdocs.objects.filter(username=a)
        if list(z) == []:
            data = sdocs.objects.create(name=n,username=a, photo=b,quali=c,action='pending')
            data.save()
            return render(request, 'uploadstudent.html')
        else:
            d = sdocs.objects.filter(username=a)
            d.update(photo=b,quali=c)
            return redirect(profile)
    else:
        return render(request, 'uploadstudent.html',)
#admin view request of students
def srequest(request):
    if request.method == 'GET':
         d = sdocs.objects.filter(action='pending')
         return render(request,'srequest.html',{'r':d})
    else:
        return render(request,'srequest.html')
#admin reject
def sdelete(request):
    if request.method == 'POST':
        a = request.POST['b2']
        d = sdocs.objects.filter(username=a)
        d.delete()
        return redirect(profile)
    else:
        return render(request,'srequest.html')
#admin confirm
def supdate(request):
    if request.method == 'POST':
        a = request.POST['b1']
        d = sdocs.objects.filter(username=a)
        d.update(action='confirm')
        return redirect(profile)
    else:
        return render(request,'srequest.html')

def team(request):
    return render(request, 'team.html')

def testimonial(request):
    return render(request, 'testimonial.html')

def c1(request):
    return render(request, 'c1.html')
def c2(request):
    return render(request, 'c2.html')
def c3(request):
    return render(request, 'c3.html')
def c4(request):
    return render(request, 'c4.html')
def c5(request):
    return render(request, 'c5.html')
def c6(request):
    return render(request, 'c6.html')
def c7(request):
    return render(request, 'c7.html')

def detail(request):
    return render(request,'detail.html')

