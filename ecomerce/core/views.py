from django.shortcuts import get_object_or_404, render
from .models import (
    Category,
    Vendor,
    Product,
    ProductImage,
    Order,
    OrderItem,
    ProductReview,
    Wishlist,
    Address
)


def index(request):
    bannans = Product.objects.all()
    categories = Category.objects.all()

    context = {
        "products": bannans,
        "categories": categories
    }

    return render(request, 'core/index.html', context)

def product_list_view(request):
    bannans = Product.objects.all().order_by("-id")
    categories = Category.objects.all()

    context = {
        "Products": bannans,
        "categories": categories
    }
    return render(request, 'core/product.html', context)


def category_list_view(request):
    categories = Category.objects.all()
    context = {
        "category": categories,
    }

    return render(request, 'core/catigory.html', context)


def category_Product_list_view(request, cid):
    category = Category.objects.get(cid=cid)
    products = Product.objects.filter(
        product_status="available",
        category=category
    )

    context = {
        "category": category,
        "products": products
    }

    return render(request, 'core/category-list.html', context)

def product_ditail_view(request, pid):
    product = Product.objects.get(pid=pid)
    #product = get_object_or_404(Product, pid=pid)
    context = {
        "product": product
    }
    return render(request, 'core/product-detail.html', context)


