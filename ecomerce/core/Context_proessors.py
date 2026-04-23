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


def default(request):
    Categories = Category.objects.all()

    return{
        "categories": Categories
    }

