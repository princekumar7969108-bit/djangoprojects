from django.shortcuts import render,redirect
from .forms import AddBooks
from .models import Book

# Create your views here.
def home(request):
    return render(request,'home.html')
def addbooks(request):
    if(request.method=="GET"):
        form_instance=AddBooks()
        context={'form':form_instance}
        return render(request,'addbooks.html',context)


    if(request.method=="POST"):
        form_instance = AddBooks(request.POST,request.FILES)
        if (form_instance.is_valid()):
            form_instance.save()
            # data = form_instance.cleaned_data
            # print(data)
            # t=data['Title']
            # a=data['Author']
            # p=data['Price']
            # pg=data['pages']
            # l=data['language']
            # b=Book.objects.create(title=t,author=a,price=p,pages=pg,language=l)
            # b.save()

            return redirect('books:viewbooks')


def viewbooks(request):
    b=Book.objects.all()
    context={'books':b}
    return render(request,'viewbooks.html',context)



def bookdetail(request,i):
    if(request.method=="GET"):
        b=Book.objects.get(id=i)
        context={'book':b}
        return render(request,'bookdetail.html',context)


def editbook(request,i):
    b=Book.objects.get(id=i)
    form_instance = AddBooks(request.POST, request.FILES,instance=b)
    if (form_instance.is_valid()):
        form_instance.save()
        return redirect('books:viewbooks')

    if(request.method=="GET"):
        b=Book.objects.get(id=i)
        form_instance=AddBooks(instance=b)
        context={'form':form_instance}
        return render(request,'editbook.html',context)


def deletebook(request,i):
    b=Book.objects.get(id=i)
    b.delete()
    return redirect('books:viewbooks')
