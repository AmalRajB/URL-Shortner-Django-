from django.urls import path
from authapp import views

urlpatterns = [
    path('signup',views.signupfn,name='signup'),
    path('login',views.loginfn,name='login'),
    path('logout',views.logoutfn,name='logout'),
    path('',views.welcomefn,name='welcome'),

]
