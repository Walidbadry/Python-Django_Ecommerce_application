from django.db import models
from django.utils.html import mark_safe
#from django.contrib.auth.models import User
from django.conf import settings
from shortuuid.django_fields import ShortUUIDField
import uuid


# ==============================
# Upload Path
# ==============================
def user_directory_path(instance, filename):
    user_id = instance.user.id if instance.user else "default"
    return f"user_{user_id}/{filename}"


# ==============================
# Choices
# ==============================
STATUS_CHOICES = (
    ('available', 'Available'),
    ('out_of_stock', 'Out of Stock'),
    ('discontinued', 'Discontinued'),
)

RATING = (
    (1, '⭐'),
    (2, '⭐⭐'),
    (3, '⭐⭐⭐'),
    (4, '⭐⭐⭐⭐'),
    (5, '⭐⭐⭐⭐⭐'),
)


# ==============================
# Category
# ==============================
class Category(models.Model):
    cid = ShortUUIDField(unique=True, length=10, max_length=20, prefix='cat_')
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='category')

    class Meta:
        verbose_name_plural = 'Categories'

    def category_image(self):
        if self.image:
            return mark_safe(f'<img src="{self.image.url}" width="50" height="50" />')
        return 'No Image'

    def __str__(self):
        return self.title


# ==============================
# Vendor
# ==============================
class Vendor(models.Model):
    vid = ShortUUIDField(unique=True, length=10, max_length=20, prefix='ven_')

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='vendor')

    description = models.TextField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    chat_resp_time = models.CharField(max_length=100, blank=True, null=True)
    shipping_time = models.CharField(max_length=100, blank=True, null=True)

    rating = models.DecimalField(max_digits=3, decimal_places=2, blank=True, null=True)

    days_return = models.CharField(max_length=100, blank=True, null=True)
    warranty_period = models.CharField(max_length=100, blank=True, null=True)

    user = models.ForeignKey(settings.AUTH_USER_MODEL , on_delete=models.SET_NULL, null=True)

    class Meta:
        verbose_name_plural = 'Vendors'

    def vendor_image(self):
        if self.image:
            return mark_safe(f'<img src="{self.image.url}" width="50" height="50" />')
        return 'No Image'

    def __str__(self):
        return self.name


# ==============================
# Product
# ==============================
class Product(models.Model):
    pid = ShortUUIDField(unique=True, length=10, max_length=20, prefix='pro_')
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='product')

    description = models.TextField(blank=True, null=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    specifications = models.TextField(blank=True, null=True)
    tags = models.CharField(max_length=200, blank=True, null=True)

    product_status = models.CharField(choices=STATUS_CHOICES, max_length=20, default='available')

    in_stock = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    digital = models.BooleanField(default=False)

    sku = models.CharField(max_length=100, unique=True, blank=True, null=True)

    rating = models.IntegerField(choices=RATING, default=5)

    category = models.ForeignKey('Category', on_delete=models.SET_NULL, null=True, related_name='products')
    vendor = models.ForeignKey('Vendor', on_delete=models.SET_NULL, null=True, related_name='products')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Products"

    def save(self, *args, **kwargs):
        if not self.sku:
            self.sku = f"SKU-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)

    def product_image(self):
        if self.image:
            return mark_safe(f'<img src="{self.image.url}" width="50" height="50" />')
        return "No Image"

    def get_discount_percentage(self):
        if self.old_price and self.old_price > self.price:
            return round((self.old_price - self.price) / self.old_price * 100, 2)
        return 0

    def __str__(self):
        return self.title


# ==============================
# Product Images
# ==============================
class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='product_images')
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.product.title}"


# ==============================
# Cart / Order
# ==============================
class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    paid = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Orders"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def total(self):
        return self.quantity * self.price


# ==============================
# Review
# ==============================
class ProductReview(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')

    rating = models.IntegerField(choices=RATING, default=5)
    review = models.CharField(max_length=200, blank=True, null=True)

    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Product Reviews"


# ==============================
# Wishlist
# ==============================
class Wishlist(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = "Wishlists"


# ==============================
# Address
# ==============================
class Address(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Addresses"