from django.shortcuts import render
from BlogApp.models import Post, Categoria

# Create your views here.

def Blog(request):
    post=Post.objects.all()
    categoria=Categoria.objects.all()
    return render (request, "BlogApp/Blog.html", {"posts": post, "categoria": categoria})


def categoria(request, categoria_id):

    lacategoria=Categoria.objects.get(id=categoria_id)

    posts=Post.objects.filter(categoria=lacategoria)

    return render(request, "BlogApp/categorias.html", {"categoria": lacategoria, "posts": posts})