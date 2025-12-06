from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/<str:title>/",views.show_entry,name="show_entry"),
    path("search/",views.search,name="search"),
    path("create/",views.create_new,name="new_page")  
]
