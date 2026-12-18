from django import forms
from main.models import Category, Author, Book
from accounts.models import Profile

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
        labels = {
            'cat_name': 'Kategoriya Nomi',
            'cat_slug': 'Kategoriya Slugi',
        }
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'gemini-input'}),
            'cat_slug': forms.TextInput(attrs={'class': 'gemini-input'}),
        }

class UzbekClearableFileInput(forms.ClearableFileInput):
    initial_text = "Hozirgi rasm"
    input_text = "Yangi rasm tanlash"
    clear_checkbox_label = "Rasmni o'chirish"

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'
        labels = {
            'category':'Kategoriya',
            'author':'Muallif',
            'book_name':'Nomi',
            'book_slug':'Slugi',
            'book_desc':'Tavsif',
            'book_price':'Narxi',
            'book_is_active':'Mavjudligi',
            'book_created_at':'Yaratilgan vaqti',
            'book_image':'Rasmi'
        }
        widgets = {
            "category": forms.Select(attrs={"class": "gemini-select"}),
            "author": forms.SelectMultiple(attrs={"class": "gemini-multi-select", "size": "4"}),
            "book_name": forms.TextInput(attrs={"class": "gemini-input"}),
            "book_slug": forms.TextInput(attrs={"class": "gemini-input"}),
            "book_desc": forms.Textarea(attrs={"class": "gemini-textarea", "rows": 4}),
            "book_price": forms.NumberInput(attrs={"class": "gemini-input"}),
            "book_is_active": forms.CheckboxInput(attrs={"class": "gemini-checkbox"}),
            "book_created_at": forms.DateTimeInput(attrs={"class": "gemini-datetime", "type": "datetime-local"}),
            "book_image": UzbekClearableFileInput(attrs={"class": "gemini-file"}),
        }