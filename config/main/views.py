from django.shortcuts import render
from .models import Book, Category
from main.form import CategoryForm, BookForm
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View

# Create your views here.

class HomePage(View):
    def get(self, request):
        return render(request, 'index.html')

class BooksView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        search = self.request.GET.get('search',None)
        if search:
            return Book.objects.filter(book_name__icontains=search, book_is_active=True)
        else:
            return Book.objects.filter(book_is_active=True)

class BookDetail(DetailView):
    model = Book
    template_name = 'book_detail.html'
    context_object_name = 'book'
    pk_url_kwarg = 'pk'

class BookAdd(CreateView):
    model = Book
    template_name = 'book_add.html'
    form_class = BookForm
    success_url = reverse_lazy('books')

class BookUpdate(UpdateView):
    model = Book
    template_name = 'book_update.html'
    form_class = BookForm
    success_url = reverse_lazy('books')

class BookDelete(DeleteView):
    model = Book
    template_name = 'book_delete.html'
    success_url = reverse_lazy('books')
    # context_object_name = 'book_delete'



class CategoriesView(ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        categories = Category.objects.all()
        return categories

    def get_queryset(self):
        search = self.request.GET.get('search',None)
        if search:
            return Category.objects.filter(cat_name__icontains=search)
        else:
            return Category.objects.all()

class CategoryAdd(CreateView):
    model = Category
    template_name = 'category_add.html'
    form_class = CategoryForm
    success_url = reverse_lazy('categories')

class CategoryUpdate(UpdateView):
    model = Category
    template_name = 'category_update.html'
    form_class = CategoryForm
    success_url = reverse_lazy('categories')

class CategoryDelete(DeleteView):
    model = Category
    template_name = 'category_delete.html'
    success_url = reverse_lazy('categories')
    # context_object_name = 'category_delete'

# FUNKSIYALAR

# def book_list(request):
#     books = Book.objects.all()
#     context = {
#         'books':books
#     }
#     return render(request,'book_list.html',context)

# def book_detail(request, pk):
#     book = Book.objects.get(id=pk)
#     context = {
#         'book':book
#     }
#     return render(request,'book_detail.html',context)