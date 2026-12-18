from django.urls import path
from main.views import HomePage, BooksView, BookDetail, BookAdd, BookUpdate, BookDelete, CategoriesView, CategoryAdd, CategoryUpdate, CategoryDelete

urlpatterns = [
    path('', HomePage.as_view(), name='main'),
    path('books/', BooksView.as_view(), name='books'),
    path('book-detail/<int:pk>', BookDetail.as_view(), name='book_detail'),
    path('book-add/', BookAdd.as_view(), name='book_add'),
    path('book-update/<int:pk>', BookUpdate.as_view(), name='book_update'),
    path('book-delete/<int:pk>', BookDelete.as_view(), name='book_delete'),
    path('categories/', CategoriesView.as_view(), name='categories'),
    path('category-add/', CategoryAdd.as_view(), name='category_add'),
    path('category-update/<int:pk>', CategoryUpdate.as_view(), name='category_update'),
    path('category-delete/<int:pk>', CategoryDelete.as_view(), name='category_delete'),
]