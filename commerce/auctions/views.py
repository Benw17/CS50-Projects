from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from .models import User, Auction, Comment, Bid


def index(request):

    listed_items = Auction.objects.all()

    return render(request, "auctions/index.html", {
        "listed_items" : listed_items,
        "categories" : Auction.categories,
    })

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

def list_item(request):
    #This will be an attempt to list an item
    user = request.user

    if not user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))

    elif request.method == "GET":
        #List an item, host an auction.
        return render(request, "auctions/list.html", {
            "categories" : Auction.categories
        })
    elif request.method == "POST":
        #Create new auction listing inside the database.
        if request.POST['title'] and request.POST['description'] and request.POST['category']:
            new_auction = Auction(
                title=request.POST['title'],
                listing_user=user,
                image_url=request.POST['url'],
                category=request.POST['category'],
                starting_price=request.POST['starting_price'],
                current_price=request.POST['starting_price'],
                description=request.POST['description'],
                winner=user,
                active=1,
            )
            new_auction.save()

            return HttpResponseRedirect(reverse("index"))
    else:
        return HttpResponseRedirect(reverse("index"))

def view_listings(request, listing):
    user = request.user

    if not user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))

    #User attempting to make a bid.
    if request.method == "POST":

        if 'Bid' in request.POST:
            ID = request.POST['ID']
            new_bid = int(request.POST['Bid'])
            bids_on_listing = Bid.objects.filter(auction=ID).order_by('-bid_value')
            listing_auction = Auction.objects.get(listing=ID)
            start_price = listing_auction.starting_price

            # Check if bid is higher than other bids.
            if start_price:
                if start_price > new_bid:
                    return_listing = Auction.objects.get(pk=listing)
                    is_watchlist = user.watchlist.filter(listing=listing)

                    return render(request, "auctions/view_list.html", {
                        "message" : "Error, bid price does not meet requirements.",
                        "listing" : return_listing,
                        "watchlist" : is_watchlist,
                    })

            if bids_on_listing:
                for bid in bids_on_listing:
                    if bid.bid_value >= new_bid:
                        #If the bid isn't higher than previous or starting price. Return failure.
                        return_listing = Auction.objects.get(pk=listing)
                        is_watchlist = user.watchlist.filter(listing=listing)

                        return render(request, "auctions/view_list.html", {
                            "message" : "Error, bid price does not meet requirements.",
                            "listing" : return_listing,
                            "watchlist" : is_watchlist,
                        })

            #Create a new bid object.
            submit_bid = Bid.objects.create(
                auction=Auction.objects.get(pk=ID),
                user=request.user,
                bid_value=new_bid,
                )

            #Update the auction's current price.
            update_auction = Auction.objects.get(pk=ID)
            update_auction.current_price = new_bid
            update_auction.winner = request.user
            update_auction.save()
            submit_bid.save()

            return HttpResponseRedirect(f'{ID}')

        if 'comment' in request.POST:
            ID = request.POST['ID']
            add_comment = Comment.objects.create(
                auction=Auction.objects.get(pk=ID),
                user = request.user,
                comment_text = request.POST['comment'],
                )

            return HttpResponseRedirect(f'{ID}')

    elif request.method == "GET":

        #Return the user with the listing they request.
        return_listing = Auction.objects.get(pk=listing)
        comment_object = Comment.objects.filter(auction=listing)
        is_watchlist = user.watchlist.filter(listing=listing)

        return render(request, "auctions/view_list.html", {
            "listing" : return_listing,
            "watchlist" : is_watchlist,
            "comments" : comment_object,
        })
    else:
        return HttpResponseRedirect(reverse("index"))

def watchlist(request):
    #Return to the user there watchlisted posts
    user = request.user

    if not user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))

    if request.method == "POST":
        ID = request.POST['ID']

        if 'Remove' in request.POST:
            remove_too_watchlist = user.watchlist.remove(ID)
            return HttpResponseRedirect(reverse('index'))

        if 'Add' in request.POST:
            add_too_watchlist = user.watchlist.add(ID)
            return HttpResponseRedirect(reverse('watchlist'))

    if request.method == "GET":
        users_watchlist = user.watchlist.all()

        return render(request, "auctions/watchlist.html",   {
            "watchlist" : users_watchlist,
        })

def my_listings(request):

    #Return the listings of a logged in user.
    user = request.user

    if not user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))

    if request.method == "POST":

        #Let's users cancel there auctions. TODO assign the winner when the seller cancels the listing
        if 'End' in request.POST and 'ID' in request.POST:
            ID = request.POST['ID']
            end_listing = Auction.objects.get(listing=ID)
            end_listing.active = 0
            end_listing.save()

        return HttpResponseRedirect(reverse("index"))

    if request.method == "GET":
        user_listings = Auction.objects.filter(listing_user=request.user.id)

        return render(request, "auctions/my_listings.html", {
            "user_listings" : user_listings,
        })
def winning(request):
    user = request.user
    #Check if user is logged in or not, if not redirect to the login page.
    if not user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))

    auctions = Auction.objects.filter(winner=request.user)
    return render(request, "auctions/winning.html", {
        "auctions" : auctions,

    })

def categories(request):
    #Return the user with a page only containing the category they requested
    try:
        search_category = Auction.objects.filter(category=request.GET['category'])

        return render(request, "auctions/categories.html", {
            "listings" : search_category,
    })

    except KeyError:
        return HttpResponseRedirect(reverse("index"))



