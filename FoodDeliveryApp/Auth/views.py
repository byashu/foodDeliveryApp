from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
# Create your views here.
def registeru(request):
    if request.method=="POST":
        un = request.POST.get("username")
        em = request.POST.get("email")
        password = request.POST.get("password")
        cpassword = request.POST.get("cpassword")
        obj = User.objects.filter(username=un).exists()
        if obj:
            return render(request,'Auth/register.html',{'error':'User Already Exists....Please try again'})
        elif password!=cpassword:
             return render(request,'Auth/register.html',{'error':'Password and Confirm Password does not matched...'})
        
        else:
          obj = User.objects.create_user(username=un,password=password,email=em)
          obj.save()
          return redirect("loginu")
    else:

        return render(request,'Auth/register.html')
    
def loginu(request):
    if request.method =="POST":
        em= request.POST.get("email")
        ps = request.POST.get("password")
        try:
            user = User.objects.get(email=em)

        except User.DoesNotExist:
            return render(request,"Auth/login.html",{"error":"User Does not Exists.....Please try again"})
        user = authenticate(request,username=user.username,password=ps)
        if user is not None:
            login(request,user)
            return redirect("home")
        else:
            return render(request,"Auth/login.html",{"error":"Invalid Credentials"})
                    
    else:
        return render(request,'Auth/login.html')
    
def logoutu(request):
    logout(request)
    return redirect("loginu")