from django.db import models
from django.utils.text import slugify

# Create your models here.

class Category(models.Model):
    cat_name = models.CharField(max_length=100)
    cat_slug = models.SlugField(max_length=100,unique=True)

    def __str__(self):
        return f'{self.pk} -> {self.cat_name}'

class Author(models.Model):
    auth_name = models.CharField(max_length=100)
    auth_last_name = models.CharField(max_length=100)
    auth_desc = models.TextField(blank=True,null=True)

    def __str__(self):
        return f"{self.pk} -> {self.auth_name} {self.auth_last_name}"

class Book(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT,verbose_name='kategoriya')
    author = models.ManyToManyField(Author)
    book_name = models.CharField(max_length=100)
    book_slug = models.SlugField(max_length=100,unique=True)
    book_desc = models.TextField(blank=True,null=True)
    book_price = models.DecimalField(max_digits=10, decimal_places=2)
    book_is_active = models.BooleanField(default=True)
    book_created_at = models.DateTimeField(auto_now_add=True)
    book_image = models.ImageField(upload_to='book_image/',blank=True,null=True)

    def __str__(self):
        return f'{self.pk} -> {self.book_name}'
    