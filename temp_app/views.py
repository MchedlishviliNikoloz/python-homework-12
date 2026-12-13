from django.shortcuts import redirect, render
from django.db.models import F, Q
from .models import Movie
from decimal import Decimal

# Create your views here.

def movie_assignments(request):
    movies = Movie.objects.all()

    context = {
        "all_movies": movies.order_by("ticket_price"),

        "cheapest_movies": movies.order_by("ticket_price")[:5],

        "high_rated_long_movies": movies.filter(rating__gte=8, duration__gt=120,).order_by("-rating"),

        "titles_directors": movies.values("title", "director"),

        "price_range_movies": movies.filter(ticket_price__gte=20, ticket_price__lte=80,),

        "s_or_the_movies": movies.filter(Q(title__istartswith="S") | Q(title__istartswith="The")),

        "long_or_cheap_movies": movies.filter(Q(duration__gt=150) | Q(ticket_price__lt=30)).distinct(),

        "fantasy_or_nolan_movies": movies.filter(Q(genre__iexact="Fantasy", rating__gt=8) | Q(director="Christopher Nolan")).distinct(),

        "rating_greater_than_price": movies.filter(rating__gt=F("ticket_price")),
    }

    return render(request, "movies.html", context)

def increase_prices(request):
    Movie.objects.update(
        ticket_price=F("ticket_price") + Decimal("5")
    )
    return redirect("movie_assignments")