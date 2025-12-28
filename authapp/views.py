from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import  login,logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache


def signupfn(request):
    if request.method =='POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request,'signup.html',{'form':form})
@never_cache
def loginfn(request):
    if request.user.is_authenticated:
        return redirect('home')
    elif request.method =="POST":
        form = AuthenticationForm(data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request,'login.html',{'form':form})
                

@never_cache
@login_required(login_url='login')
def logoutfn(request):
    if request.method =='POST':
        logout(request)
        return redirect('welcome')
    return render(request,'logout.html',{'user':request.user})

def welcomefn(request):
    if request.user.is_authenticated:   
        return redirect('home')
    return render(request,'welcome.html')

        
