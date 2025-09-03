from django.shortcuts import render,redirect
from django.contrib import messages
from .models import *
def signup(request):
    if request.method == "POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirmpassword=request.POST.get('cpassword')
        try:
            log=LoginInfo.objects.get(email=email)
            if log:
                messages.error(request,'Already Registered.')
                return redirect('signup')
        except LoginInfo.DoesNotExist:
            if password != confirmpassword :
                messages.error(request,"Password and Confirm Password are not same.")
                return redirect('signup')
            user=LoginInfo(username=name,email=email,password=password)
            user.save()
            messages.success(request,"Registered Successfully.")
            return redirect('login')
    return render(request,'signup.html')
def login(request):
    if request.method == "POST":
        email=request.POST.get('email')
        password=request.POST.get('password')

        try:
            user=LoginInfo.objects.get(email=email,password=password)
            if user:
                request.session['userid']=user.id
                messages.success(request,'Logged In')
                return redirect('taskbar')
        except LoginInfo.DoesNotExist:
            messages.error(request,'User Doesnot Exist')
            return redirect('login')
    return render(request,'login.html')
def taskbar(request):
    if 'userid' not in request.session:
        messages.error(request,'Login First')
        return redirect('login')
    return render(request,'taskbar.html')
def logout(request):
    if 'userid' in request.session:
        del request.session['userid']
        messages.success(request,"Logged out successfully.")
        return redirect('login')
    else:
        messages.error(request,'Already Logged Out')
        return redirect('login')
def todo(request):
    if 'userid' not in request.session:
        messages.success(request,"You are not logged in.")
        return redirect('login')
    if request.method == "POST":
        title=request.POST.get('title')
        status=request.POST.get('status')
        login=LoginInfo.objects.get(id=request.session['userid'])
        to=Todo(title=title,status=status,login=login)
        to.save()
        messages.success(request,"Task added successfully.")
        return redirect('taskbar')

def viewtask(request):
    if 'userid' not in request.session:
        messages.error(request,'You are not logged In.')
        return redirect('login')
    login=LoginInfo.objects.get(id=request.session['userid'])
    view=Todo.objects.filter(login=login)
    return render(request,'viewtask.html',{'view':view})
def update(request):
    if request.method == "POST":
        todo_id = request.POST.get("todo_id")
        new_status = request.POST.get("status")
        l=request.POST.get('loginn')
        s=(Todo.objects
                    .filter(srno=todo_id, login=l)
                    .update(status=new_status))
        
        messages.success(request,'Updated Successfully.')
    return redirect("viewtask")
