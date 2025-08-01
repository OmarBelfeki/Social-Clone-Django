from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post, Like, Comment, Follow
from django.contrib.auth.models import User


@login_required
def feed(request):
    following_users = Follow.objects.filter(follower=request.user).values_list("following", flat=True)
    posts = Post.objects.filter(author__in=following_users).order_by("-created_at")
    return render(request, "core/feed.html", {"posts": posts})


@login_required
def create_post(request):
    if request.method == "POST":
        content = request.POST.get("content")
        if content:
            Post.objects.create(author=request.user, content=content)
        return redirect("feed")
    return render(request, "core/create_post.html")


@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    Like.objects.get_or_create(user=request.user, post=post)
    return redirect("feed")


@login_required
def comment_post(request, post_id):
    post = get_object_or_404(User, id=post_id)
    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            Comment.objects.create(user=request.user, post=post, text=text)
    return redirect("feed")


@login_required
def follow_user(request, user_id):
    user_to_follow = get_object_or_404(User, id=user_id)
    if user_to_follow != request.user:
        Follow.objects.get_or_create(follower=request.user, following=user_to_follow)
    return redirect("feed")
