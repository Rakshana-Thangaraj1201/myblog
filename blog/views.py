from django.shortcuts import render, redirect
from .models import Post, Comment
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.core.paginator import Paginator

def home(request):
    query = request.GET.get('q')
    posts = Post.objects.all().order_by('-created_at')

    if query:
        posts = posts.filter(title__icontains=query)

    paginator = Paginator(posts, 5)
    page = request.GET.get('page')
    posts = paginator.get_page(page)

    return render(request, 'home.html', {'posts': posts})


@login_required
def create_post(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        image = request.FILES.get('image')
        Post.objects.create(title=title, content=content, image=image, author=request.user)
        return redirect('home')
    return render(request, 'create_post.html')


@login_required
def like_post(request, post_id):
    post = Post.objects.get(id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return JsonResponse({'count': post.total_likes()})


@login_required
def add_comment(request, post_id):
    post = Post.objects.get(id=post_id)
    text = request.POST['text']
    Comment.objects.create(post=post, user=request.user, text=text)
    return redirect('home')


@login_required
def edit_post(request, post_id):
    post = Post.objects.get(id=post_id)

    if request.user == post.author:
        if request.method == "POST":
            post.title = request.POST['title']
            post.content = request.POST['content']
            post.save()
            return redirect('home')

    return render(request, 'edit_post.html', {'post': post})


@login_required
def delete_post(request, post_id):
    post = Post.objects.get(id=post_id)
    if request.user == post.author:
        post.delete()
    return redirect('home')
