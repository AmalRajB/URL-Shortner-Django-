from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import shorturlform ,searchform
from .models import shorturl
from django.core.paginator import Paginator
from django.views.decorators.cache import never_cache

@login_required(login_url='login')
def createurlfn(request):
    if request.method =='POST':
        form = shorturlform(request.POST)
        if form.is_valid():
            count = shorturl.objects.filter(user = request.user).count()
            if count<5:
                data = form.save(commit=False)
                data.user = request.user
                data.save()
                return redirect('home')
            else:
                msg = 'you can only add 5 links..'
                form = shorturlform() 
                context = {
                    'msg':msg,
                    'form':form
                }
                return render (request,'urlform.html',context)
    else:
        form = shorturlform() 
    return render (request,'urlform.html',{'form':form})

def redirect_url(request, short_url):
    url = get_object_or_404(shorturl, short_url=short_url)
    return redirect(url.original_url)
@never_cache
@login_required(login_url='login')
def editfn(request,id):
    data = shorturl.objects.get(pk=id)
    if request.method =='POST':
        form = shorturlform(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = shorturlform(instance=data)
    return render(request,'edit.html',{'form':form}) 
@never_cache
@login_required(login_url='login')
def deletefn(request,id):
    data = shorturl.objects.get(pk=id)
    if request.method =='POST':
        data.delete()
        return redirect('home')
    return render(request,'delete.html',{'data':data})
@never_cache
@login_required(login_url='login')    
def searchfn(request):
    if request.method =='GET':
        form = searchform(request.GET)
        result =[]
        if form.is_valid():
            query = form.cleaned_data['title']
            result = shorturl.objects.filter(user=request.user,title__icontains=query)
        return render(request,'search.html',{'form':form,'result':result})
@never_cache        
@login_required(login_url='login')
def homefn(request):
    data = shorturl.objects.filter(user=request.user)
    paginator = Paginator(data,2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'home.html', {'page_obj': page_obj})

















































# @login_required(login_url='login')    
# def searchfn(request):
#     if request.method =='GET':
#         form = searchform(request.GET)
#         result =[]
#         data = shorturl.objects.filter(user=request.user)
#         if form.is_valid():
#             query = form.cleaned_data['title']
#             if data:
#                 result=data.filter(Q(title__icontains=query))
#         return render(request,'search.html',{'form':form,'result':result})
        



