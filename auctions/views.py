from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render,redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST


from .models import User, Listings


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")
@login_required
def create_listings(request):
    if request.method=="POST":
        title=request.POST["title"]
        description=request.POST["description"]
        price=request.POST["price"]
        image_url=request.POST["image_url"]
        new_list=Listings(
            title=title,
            description=description,
            price=price,
            image_url=image_url,
            owner= request.user
        )   
        new_list.save()
        return redirect ("index")

    else:
        return render (request, "auctions/create_listings.html")

def index(request):
    active_listing= Listings.objects.all()
    return render(request, "auctions/index.html",{
         "listings": active_listing
    })

def listing(request, listing_id):
    listing = get_object_or_404(Listings, pk=listing_id)

    if request.user.is_authenticated:
        if request.user in listing.watchlist.all():
            is_in_watchlist = True
        else:
            is_in_watchlist = False
    else:
        is_in_watchlist = False

    return render(request, "auctions/listing.html", {
        "listing": listing,
        "is_in_watchlist": is_in_watchlist
    })

@login_required
@require_POST
def toggle_watchlist(request,listing_id):
    listings=get_object_or_404(Listings,pk=listing_id)
    if request.user in listings.watchlist.all():
        listings.watchlist.remove(request.user)
    else:
        listings.watchlist.add(request.user)
    return redirect ("index")

@login_required
def watchlist(request):
    user_listings=request.user.watchlist_listings.all()
    return render(request, "auctions/watchlist.html", {
        "listings": user_listings
    })
    
# Create your views here.
