from django.urls import path
from . import views

urlpatterns = [
    path("", views.movie_assignments, name="movie_assignments"),
    path("increase-prices/", views.increase_prices, name="increase_prices"),
]