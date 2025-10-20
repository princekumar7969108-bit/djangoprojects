from django.shortcuts import render,redirect
from .forms import AddBooks
from .models import Book

# Create your views here.
# def home(request):
#     return render(request,'home.html')
from django.views import View
class Home(View):
    def get(self,request):
        return render(request,'home.html')


class AddBook(View):
    def get(self,request):
        form_instance=AddBooks()
        context={'form':form_instance}
        return render(request,'addbooks.html',context)

    def post(self,request):
        form_instance=AddBooks(request.POST,request.FILES)
        if(form_instance.is_valid()):
            form_instance.save()
            return redirect('books:viewbooks')

class ViewBook(View):
    def get(self,request):
        b=Book.objects.all()
        context={'books':b}
        return render(request,'viewbooks.html',context)


class BookDetail(View):
    def get(self,request,i):
        b=Book.objects.get(id=i)
        context={'book':b}
        return render(request,'bookdetail.html',context)

class EditBook(View):
    def get(self,request,i):
        b=Book.objects.get(id=i)
        form_instance=AddBooks(instance=b)
        context={'form':form_instance}
        return render(request,'editbook.html',context)

    def post(self,request,i):
        b=Book.objects.get(id=i)
        form_instance=AddBooks(request.POST,request.FILES,instance=b)
        if(form_instance.is_valid()):
            form_instance.save()
            return redirect('books:viewbooks')


class DeleteBook(View):
    def get(self,request,i):
        b=Book.objects.get(id=i)
        b.delete()
        return redirect('books:viewbooks')

from django.db.models import Q

class Search(View):
    def get(self,request):
        query=request.GET['q']
        # print(query)
        if query:
            b=Book.objects.filter(Q(title__icontains=query)|Q(author__icontains=query)|Q(language__icontains=query))
            context={'book':b}
        return render(request,'search.html',context)























# def addbooks(request):
#     if(request.method=="GET"):
#         form_instance=AddBooks()
#         context={'form':form_instance}
#         return render(request,'addbooks.html',context)
#
#
#     if(request.method=="POST"):
#         form_instance = AddBooks(request.POST,request.FILES)
#         if (form_instance.is_valid()):
#             form_instance.save()
#             # data = form_instance.cleaned_data
#             # print(data)
#             # t=data['Title']
#             # a=data['Author']
#             # p=data['Price']
#             # pg=data['pages']
#             # l=data['language']
#             # b=Book.objects.create(title=t,author=a,price=p,pages=pg,language=l)
#             # b.save()
#
#             return redirect('books:viewbooks')
#

# def viewbooks(request):
#     b=Book.objects.all()
#     context={'books':b}
#     return render(request,'viewbooks.html',context)
#


# def bookdetail(request,i):
#     if(request.method=="GET"):
#         b=Book.objects.get(id=i)
#         context={'book':b}
#         return render(request,'bookdetail.html',context)


# def editbook(request,i):
#     b=Book.objects.get(id=i)
#     form_instance = AddBooks(request.POST, request.FILES,instance=b)
#     if (form_instance.is_valid()):
#         form_instance.save()
#         return redirect('books:viewbooks')
#
#     if(request.method=="GET"):
#         b=Book.objects.get(id=i)
#         form_instance=AddBooks(instance=b)
#         context={'form':form_instance}
#         return render(request,'editbook.html',context)


# def deletebook(request,i):
#     b=Book.objects.get(id=i)
#     b.delete()
#     return redirect('books:viewbooks')
