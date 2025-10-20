from django.shortcuts import render,redirect
from .forms import EmployeeForm
from .models import Employee
# Create your views here.
def add(request):
    if(request.method=="GET"):
        form_instance=EmployeeForm()
        context={'form':form_instance}
        return render(request,'addemployee.html',context)

    if(request.method=="POST"):
        form_instance = EmployeeForm(request.POST,request.FILES)
        if (form_instance.is_valid()):
           form_instance.save()
           return redirect('emp:view')



def view(request):
    obj=Employee.objects.all()
    context={'details':obj}
    return render(request,'viewemployee.html',context)

