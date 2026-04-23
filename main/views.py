from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from .models import Post, Student, Category, Comment

def home(request):
    return render(request, "home.html")

def about(request):
    return render(request, "about.html")

def content(request):
    return render(request, "content.html")

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'post_list.html', {'posts': posts})

def student(request):
    students = Student.objects.all()
    return render(request, 'student.html', {'students': students})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comment = Comment.objects.filter(post=post).order_by('-created_at')
    return render(request, 'post_detail.html', {'-comment' : comment, 'post':post} )

def post_create(request):
    if request.method == 'POST':
        category_id = request.POST.get('category')
        category = get_object_or_404(Category, id=category_id)
        title = request.POST.get('title')
        content = request.POST.get('content')
        author = request.POST.get('author')
        Post.objects.create(category=category, title=title, content=content, author=author)
        return redirect('post_list')
    categories = Category.objects.all()
    return render(request, 'post_create.html', {'categories': categories })

def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        category_id = request.POST.get('category')
        category = get_object_or_404(Category, id=category_id)
        title = request.POST.get('title')
        content = request.POST.get('content')
        author = request.POST.get('author')
        if title and content and author:
            post.category = category
            post.title = title
            post.content = content
            post.author = author
            post.save()
            return redirect('post_detail', pk=post.pk)          
    categories = Category.objects.all()
    return render(request, 'post_update.html', {'post': post, 'categories': categories })

def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        post.delete()
        return redirect('post_list')
    return render(request, 'post_delete.html', {'post': post})



    