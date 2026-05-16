from django.shortcuts import render

from django_app.models import Post, Post


def post_list(request):
    posts = Post.objects.all()
    return render(request, 'templates.htm', {'posts': posts})