
from django.urls import path , include

urlpatterns = [
    path('',include('authapp.urls')),
    path('crudapp/',include('crudapp.urls')),

]
