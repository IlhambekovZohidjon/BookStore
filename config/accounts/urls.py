from django.urls import path
from accounts.views import login_page, logout_page, profile
from main.views import HomePage

urlpatterns = [
    path('', HomePage.as_view(), name='main'),
    path('login/',login_page,name='login'),
    path('logout/',logout_page,name='logout'),
    path('profile/',profile,name='profile'),
]