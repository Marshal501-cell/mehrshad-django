from django.contrib.auth.decorators import login_required
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from products.models import Product

from .models import CartItem


@login_required
def cart_list(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    total = sum(item.line_total for item in items)
    return render(request, 'order/cart.html', {'items': items, 'total': total})


@login_required
@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    item, created = CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        CartItem.objects.filter(pk=item.pk).update(quantity=F('quantity') + 1)
    return redirect('cart')


@login_required
@require_POST
def cart_remove(request, item_id):
    item = get_object_or_404(CartItem, pk=item_id, user=request.user)
    item.delete()
    return redirect('cart')
