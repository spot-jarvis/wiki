from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/<str:title>/",views.show_entry,name="show_entry"),
    path("wiki/<str:title>/edit/",views.edit_entry,name="edit_entry"),
    path("search/",views.search,name="search"),
    path("create/",views.create_new,name="new_page")  ,
    path("random/",views.random_view,name="random")
]
