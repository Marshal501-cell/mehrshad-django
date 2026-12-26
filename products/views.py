from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .models import Comment, Like, Product


def liked_product_ids(user):
    if not user.is_authenticated:
        return set()
    return set(Like.objects.filter(user=user).values_list('product_id', flat=True))


def back_redirect(request, fallback):
    next_url = request.POST.get('next', '')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect(fallback)


def product_list(request):
    products = Product.objects.annotate(likes_count=Count('likes')).order_by('-id')
    return render(request, 'products/product_list.html', {
        'products': products,
        'liked_ids': liked_product_ids(request.user),
    })


def home(request):
    products = Product.objects.all()[:12]
    newest = Product.objects.order_by('-id')[:6]
    cheapest = Product.objects.order_by('price')[:6]
    return render(request, 'products/home.html', {'products': products, 'newest': newest, 'cheapest': cheapest})


def product_detail(request, pk):
    product = get_object_or_404(Product.objects.annotate(likes_count=Count('likes')), pk=pk)
    comments = product.comments.select_related('user')
    user_liked = request.user.is_authenticated and product.likes.filter(user=request.user).exists()
    return render(request, 'products/product_details.html', {
        'product': product,
        'comments': comments,
        'user_liked': user_liked,
    })


@login_required
@require_POST
def like_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    Like.objects.get_or_create(user=request.user, product=product)
    return back_redirect(request, 'like_list')


@login_required
def like_list(request):
    likes = Like.objects.filter(user=request.user).select_related('product')
    return render(request, 'products/liked.html', {'likes': likes})


@login_required
@require_POST
def comment_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    text = request.POST.get('text', '').strip()
    if text:
        Comment.objects.create(user=request.user, product=product, text=text)
    return redirect('product_detail', pk=product.pk)


@login_required
def comment_list(request):
    comments = Comment.objects.filter(user=request.user).select_related('product')
    return render(request, 'products/my_comments.html', {'comments': comments})
