from django.shortcuts import render

# Create your views here.
def addition(request):
    if (request.method=="POST"):
        print(request.POST['n1'])
        a=int(request.POST['n1'])
        b = int(request.POST['n2'])
        s=a+b
        context={'result':s}

        return render(request,'addition.html',context)
    if (request.method=="GET"):

        return render(request,'addition.html')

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
    if (request.method=="POST"):
        print(request.POST['n1'])
        a=float(request.POST['n1'])
        b = float(request.POST['n2'])
        s=a/(b**2)
        context={'result':s}

        return render(request,'bmi.html',context)
    if (request.method=="GET"):

        return render(request,'bmi.html')
