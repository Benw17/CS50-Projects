from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.core.paginator import Paginator
import json

from .models import User, Post, Like, Follow


def index(request):
    posts = Post.objects.all().order_by('-time')

    if request.user.is_authenticated:

        liked_posts = set(Like.objects.filter(user=request.user).values_list('post', flat=True))

        for post in posts:
            post.is_liked = post.id in liked_posts

    for post in posts:
        post.likes = Like.objects.filter(post=post).count()

    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, "network/index.html", {
        "page_obj" : page_obj,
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
            return render(request, "network/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "network/login.html")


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
            return render(request, "network/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "network/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "network/register.html")


def profile(request, username):

    # Return the users profile for the server.
    try:
        user = User.objects.get(username=username)
    except:
        return render(request, "network/error.html", {
            "error" : f"There is no user with the name {username}."
        })

    # The requested users posts. Need to paginator these posts. TODO
    posts = Post.objects.filter(user=user.id).order_by('-time')

    if request.user.is_authenticated:

        liked_posts = set(Like.objects.filter(user=request.user).values_list('post', flat=True))

        for post in posts:
            post.is_liked = post.id in liked_posts

    for post in posts:
        post.likes = Like.objects.filter(post=post).count()

    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # The requested users followers number.
    followers = Follow.objects.filter(follow=user.id)
    followers = followers.count()

    # The requested users number of followings.
    following = Follow.objects.filter(user=user.id)
    following = following.count()

    try:
        user_follows = Follow.objects.get(user=request.user, follow=user)
    except:
        user_follows = False

    return render(request, "network/profile.html", {
        "user_account" : user,
        "following" : following,
        "followers" : followers,
        "doesFollow" : user_follows,
        "page_obj" : page_obj
    })


def following(request):

    # Get the users that the request follows.
    followed_users = Follow.objects.filter(user=request.user).values_list('follow', flat=True)

    # Now get the posts of those users ^.
    posts = Post.objects.filter(user__in=followed_users).order_by('-time')

    # Paginate the posts and return to user.
    if request.user.is_authenticated:
        liked_posts = set(Like.objects.filter(user=request.user).values_list('post', flat=True))

        for post in posts:
            post.is_liked = post.id in liked_posts

    for post in posts:
        post.likes = Like.objects.filter(post=post).count()

    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)


    return render(request, "network/following.html", {
        "page_obj" : page_obj,
    })


def new(request):
    if request.method == "POST":
        # Get the input of the new post.
        content = request.POST["new-post"]

        # Apply safe checks of valid content.
        if not content:
            #Return an error to the user
            return render(request, "network/error.html", {
                "error" : "You cannot post nothing!",
            })

        if len(content) <= 0 or len(content) >= 1999:
            #Return an error to the user
            return render(request, "network/error.html", {
                "error" : "Invalid number of characters.",
            })

        # Add valid content to the database.
        new_post = Post.objects.create(user=request.user, content=content)
        new_post.save()


        # If a successful input has been added return the user to the view posts page.
        return HttpResponseRedirect(reverse("index"))

    if request.method == "GET":
        return render(request, "network/new.html")


def follow(request):
    # API Route, to allow fetch requests to follow users.
    data = json.loads(request.body)
    follow_them = data['FollowID']
    followed_user = User.objects.get(id=follow_them)
    state = data['State']

    if state == 'Follow':
        try:
            attempt_follow = Follow.objects.create(user=request.user, follow=followed_user)
            attempt_follow.save()
            num_of_followers = Follow.objects.filter(follow=followed_user)
            num_of_followers = num_of_followers.count()

            return JsonResponse({
                "Response" : "Success",
                "Num" : num_of_followers,
            })

        except:
            return JsonResponse({
                "Response" : "Failure",
            })
    else:
        try:
            attempt_unfollow = Follow.objects.get(user=request.user, follow=follow_them)
            attempt_unfollow.delete()
            num_of_followers = Follow.objects.filter(follow=followed_user)
            num_of_followers = num_of_followers.count()
            return JsonResponse({
                "Response" : "Success",
                "Num" : num_of_followers,
            })

        except:
            return JsonResponse({
                "Response" : "Failure",
            })


def like(request):
    # API Route, to allow users to like posts.
    # Check if post exists and user requesting to like exists.
    data = json.loads(request.body)

    ID = data['postId']
    if not ID:
        # Return Failure
        return render(request, "network/error.html", {
            "error" : "There was no post ID sent to the server",
        })
    PostID = Post.objects.get(id=int(ID))

    try:
        # The user has liked this post already.
        liked = Like.objects.get(user_id=request.user, post_id=PostID)
        liked.delete()
        like_count = Like.objects.filter(post=ID).count()
        return JsonResponse({
            "Response" : "Success",
            "Count" : like_count,
        })

    except:
        "This is a new like."
        # If request passes error checking, update the database. Return server side state.
        new_like = Like.objects.create(user=request.user, post=PostID)
        new_like.save()
        like_count = Like.objects.filter(post=ID).count()
        return JsonResponse({
            "Response" : "Success",
            "Count" : like_count,
        })


def edit(request):
    if request.method == "POST":
        # API Route, to allow users to edit their posts without refreshing the page.
        # Confirm client-side request is coming from the original posting user.
        data = json.loads(request.body)
        requested_post = Post.objects.get(id=data["ID"])

        if request.user == requested_post.user:
            requested_post.content = data["Update"]
            requested_post.save()

            return JsonResponse({
                "Response" : "Success",
                "Content" : requested_post.content,
            })
        else:
            return JsonResponse({
                "Response" : "Failure",
            })

