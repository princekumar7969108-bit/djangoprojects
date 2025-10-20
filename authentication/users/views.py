from django.shortcuts import render,redirect
from django.views import View
from .forms import SignupForm,LoginForm

# Create your views here.
class Home(View):
    def get(self,request):
        return render(request,'home.html')

class Register(View):
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'register.html',context)
    def post(self,request):
        form_instance=SignupForm(request.POST)
        if(form_instance.is_valid()):
            form_instance.save()
            return redirect('users:login')
        else:
            print('error')
            return render(request,'register.html',{'form':form_instance})
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
class UserLogin(View):
    def get(self,request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request,'login.html',context)

    def post(self,request):
        form_instance=LoginForm(request.POST)
        if(form_instance.is_valid()):
            u=form_instance.cleaned_data['username']
            p=form_instance.cleaned_data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                messages.success(request, "login sucessfully.")
                return redirect('users:home')
            else:
               messages.error(request,"invalid user credentials")
               return render(request,'login.html',{'form':form_instance})

class Logout(View):
    def get(self,request):
        logout(request)
        return redirect('users:login')