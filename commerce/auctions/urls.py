from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("list", views.list_item, name="list"),
    path("<int:listing>", views.view_listings, name="listing"),
    path("watchlist", views.watchlist, name="watchlist"),
    path("mylistings", views.my_listings, name="my_listings"),
    path("winning", views.winning, name="winning"),
    path("categories", views.categories, name="categories"),
]
