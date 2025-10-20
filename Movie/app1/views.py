from django.shortcuts import render,redirect
from .forms import MovieForm
from .models import  MovieDetails
# Create your views here.
def movielist(request):
    a= MovieDetails.objects.all()
    context={'details':a}
    return render(request,'movielist.html',context)


def addmovie(request):
    if(request.method=="GET"):
        form_instance=MovieForm()
        context={'form':form_instance}
        return render(request, 'addmovie.html',context)

    if(request.method=="POST"):
         form_instance=MovieForm(request.POST,request.FILES)
         if form_instance.is_valid():
             form_instance.save()
             return render(request, 'addmovie.html')


def moviedetail(request,i):
    if(request.method=="GET"):
        a=MovieDetails.objects.get(id=i)
        context={'movie':a}
        return render(request,'moviedetail.html',context)

def movieedit(request,i):
    if (request.method == "POST"):  # after submission
        a = MovieDetails.objects.get(id=i)
        form_instance = MovieForm(request.POST, request.FILES,instance=a)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('app1:movielist')


    if(request.method=="GET"):
        a=MovieDetails.objects.get(id=i)
        form_instance=MovieForm(instance=a)
        context={'form':form_instance}
        return render(request,'movieedit.html',context)

def moviedelete(request,i):
    a = MovieDetails.objects.get(id=i)
    a.delete()
    return redirect('app1:movielist')