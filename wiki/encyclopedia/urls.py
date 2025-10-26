from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("create/", views.create, name="create"), # In the real world I would sanatise the data as trusting this 'create' could expose us to threats.
    path("wiki/<str:title>/", views.load_page, name="load_page"),
    path("random/", views.random_entry, name="random"),
    path("wiki/<str:title>/edit", views.edit_page, name="edit")
]
