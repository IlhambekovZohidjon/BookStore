from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from main.models import Book

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fav_books = models.ManyToManyField(Book, verbose_name='sevimli kitoblar')
    user_name = models.CharField(max_length=50, verbose_name='ism')
    user_last_name = models.CharField(max_length=50, verbose_name='familiya')
    profile_bio = models.TextField(blank=True,null=True)

@receiver(post_save, sender=User)
def post_save_receiver(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)