from django.contrib import admin
from main.models import Category, Author, Book 

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id','cat_name','cat_slug']

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['id','auth_name', 'auth_last_name', 'auth_desc']

# class BookAdmin(admin.ModelAdmin):
#     list_display = ['id','category','author','book_name','book_slug','book_desc','book_price','book_is_active','book_created_at','book_image']
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id','category','book_name','book_slug','book_desc','book_price','book_is_active','book_created_at','book_image')  # o'zingdagi maydonlarga mosla
    filter_horizontal = ('author',)

    @admin.display(description="Mualliflar")
    def mualliflar(self, obj):
        return ", ".join(str(a) for a in obj.author.all())