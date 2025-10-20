from django.shortcuts import render

from .forms import AdditionForm
from .forms import BmiForm
from .forms import Signup
from .forms import SignupForm


# Create your views here.
def addition(request):
    if(request.method=="GET"):
        form_instance=AdditionForm()
        context={'form':form_instance}
        return render(request,'addition.html',context)


    if (request.method == "POST"):
            print(request.POST)  # submitted data
            # creating form_instance using submitted data
            form_instance = AdditionForm(request.POST)
            # check whether the data is valid
            if form_instance.is_valid():
                # process data
                data = form_instance.cleaned_data  # valid data
                print(data)
                n1 = data['num1']
                n2 = data['num2']
                s = int(n1) + int(n2)
                context = {'result': s, 'form': form_instance}

                return render(request, 'addition.html', context)


def factorial(request):
    if(request.method=="POST"):
        a=int(request.POST['n1'])
        fact=1
        for i in range(1, a+ 1):
             fact=fact*i
        context={"factorial":fact}
        return render(request,'factorial.html',context)

    if (request.method=="GET"):

        return render(request,'factorial.html')

def bmi(request):
    if(request.method=="GET"):
        form_instance=BmiForm()
        context={'form':form_instance}
        return render(request,'bmi.html',context)

    if(request.method=="POST"):
        print(request.POST)
        form_instance=BmiForm(request.POST)
        if(form_instance.is_valid()):
            data=form_instance.cleaned_data
            print(data)
            n1=data['height']
            n2=data['weight']
            bmi=(n2/(n1)**2)

            context={'result':bmi,'form':form_instance}
            return render(request,'bmi.html',context)


def signup(request):
    if(request.method=="GET"):
        form_instance=Signup()
        context={'form':form_instance}
        return render(request,'signup.html',context)
    if(request.method=="POST"):
        form_instance=Signup(request.POST)
        if(form_instance.is_valid()):
            data=form_instance.cleaned_data
            l = []
            l.append(data)
            for i in l:
                        print(i)

            context={'form':form_instance}
            return render(request,'signup.html',context)

def signupForm(request):
    if(request.method=="GET"):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'app.html',context)

    if (request.method == "POST"):
        form_instance = SignupForm(request.POST)
        if (form_instance.is_valid()):
            data = form_instance.cleaned_data
            print(data)
            w=int(data['Weight'])
            h=int(data['Height'])
            a=int(data['Age'])
            g=data['choose_gender']
            al=float(data['Activity_level'])
            print(w,h,a,g,al)
            if g=="male":
                bmr=10 * w + 6.25 * h - 5 * a + 5
            else:
                bmr=10 * w + 6.25 * h - 5 * a - 161
            c=bmr*al
            context = {'result':c,'form': form_instance}
            return render(request, 'app.html', context)
