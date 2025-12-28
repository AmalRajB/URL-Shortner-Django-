from django.urls import path
from crudapp import views

urlpatterns = [
    path('urlcreate',views.createurlfn,name='urlcreate'),
    path('url_redirect/<str:short_url>/',views.redirect_url,name='url_redirect'),
    path('update/<int:id>/',views.editfn,name='update'),
    path('delete/<int:id>/',views.deletefn,name='delete'),
    path('search',views.searchfn,name='search'),
    path('home',views.homefn,name='home'),



]