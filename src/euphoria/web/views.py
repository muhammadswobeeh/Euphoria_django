from django.shortcuts import render, get_object_or_404,redirect
from web.models import Arrivals, CategoryList, Brands,Size,Color, ProductList,Wishlist, Cart, CartItem
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json
from django.views.decorators.csrf import csrf_exempt



def index(request):
    query = request.GET.get("q")
    arrivals = Arrivals.objects.all()
    brands = Brands.objects.all()
    random_products = ProductList.objects.order_by('?')[:4]

    if query:
        men_categories = CategoryList.objects.filter(gender='men', category_title__icontains=query)
        women_categories = CategoryList.objects.filter(gender='women', category_title__icontains=query)
    else:
        men_categories = CategoryList.objects.filter(gender='men')
        women_categories = CategoryList.objects.filter(gender='women')

    if request.user.is_authenticated:
        wishlist_items = Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True)
    else:
        wishlist_items = []

    context = {
        "arrivals": arrivals,
        "men_categories": men_categories,
        "women_categories": women_categories,
        "brands": brands,
        "query": query,
        "random_products" : random_products,
        'wishlist_items': wishlist_items,
    }
    return render(request, "public/index.html", context=context)

def product(request, category_id):
    category = get_object_or_404(CategoryList, id=category_id)
    query = request.GET.get("q")

    if query:
        products = category.products.filter(title__icontains=query)
    else:
        products = category.products.all()

    # 👇 Add this block to fetch wishlist item IDs
    if request.user.is_authenticated:
        wishlist_items = Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True)
    else:
        wishlist_items = []

    context = {
        'category': category,
        'products': products,
        'query': query,
        'wishlist_items': wishlist_items,
    }
    return render(request, 'public/product.html', context=context)




def detail(request, category_id, product_id):
    product = get_object_or_404(ProductList, id=product_id, category__id=category_id)
    random_products = ProductList.objects.order_by('?')[:4]

    if request.user.is_authenticated:
        wishlist_items = Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True)
        try:
            cart = Cart.objects.get(user=request.user)
            cart_product_ids = cart.items.values_list('product_id', flat=True)
        except Cart.DoesNotExist:
            cart_product_ids = []
    else:
        wishlist_items = []
        cart_product_ids = []

    context = {
        "product": product,
        "random_products" : random_products,  
        "wishlist_items": wishlist_items,
        "cart_product_ids": cart_product_ids,
    }
    return render(request, 'public/detail.html', context)





@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(ProductList, id=product_id)
    Wishlist.objects.get_or_create(user=request.user, product=product)
    return redirect('web:wishlist')

@login_required
def remove_from_wishlist(request, product_id):
    product = get_object_or_404(ProductList, id=product_id)
    Wishlist.objects.filter(user=request.user, product=product).delete()
    return redirect('web:wishlist')


@login_required
def wishlist(request):
    items = Wishlist.objects.filter(user=request.user)
    return render(request, 'user/wishlist.html', {'wishlist_items': items})






@require_POST
@login_required
def toggle_wishlist(request):
    product_id = request.POST.get('product_id')
    try:
        product = ProductList.objects.get(id=product_id)
    except ProductList.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Product not found'}, status=404)

    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, product=product)

    if not created:
        wishlist_item.delete()
        return JsonResponse({'status': 'removed'})
    else:
        return JsonResponse({'status': 'added'})



@login_required
@csrf_exempt
def add_to_cart(request, product_id):
    product = get_object_or_404(ProductList, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = json.loads(request.body)
        size_id = data.get('size_id')
        color_id = data.get('color_id')

        size = get_object_or_404(Size, id=size_id)
        color = get_object_or_404(Color, id=color_id)

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart, product=product, size=size, color=color
        )

        if not created:
            cart_item.quantity += 1
            cart_item.save()

        return JsonResponse({'status': 'added', 'product_id': product_id})

    return redirect(request.META.get('HTTP_REFERER', 'web:index'))

@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    return redirect('web:cart')

@login_required
def cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.select_related('product')
    return render(request, 'user/cart.html', {'cart_items': items})




