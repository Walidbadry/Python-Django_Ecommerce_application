from django.contrib import admin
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


# ==============================
# Category
# ==============================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'category_image']
    search_fields = ['title']


# ==============================
# Vendor
# ==============================
@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ['name', 'vendor_image', 'user']
    search_fields = ['name']
    list_filter = ['user']


# ==============================
# Product Images (Inline)
# ==============================
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


# ==============================
# Product
# ==============================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'pid',
        'title',
        'product_image',
        'price',
        'old_price',
        'category',
        'vendor',
        'in_stock',
        'featured'
    ]

    list_filter = ['in_stock', 'featured', 'category', 'vendor']
    search_fields = ['title', 'tags']

    inlines = [ProductImageInline]

    readonly_fields = ['product_image']

    fieldsets = (
        ("Basic Info", {
            'fields': ('title', 'description', 'image', 'product_image')
        }),
        ("Pricing", {
            'fields': ('price', 'old_price')
        }),
        ("Organization", {
            'fields': ('category', 'vendor', 'user')
        }),
        ("Status", {
            'fields': ('in_stock', 'featured', 'digital', 'product_status')
        }),
    )


# ==============================
# Order Item Inline
# ==============================
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


# ==============================
# Order
# ==============================
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'total_price', 'paid', 'status', 'created_at']
    list_filter = ['paid', 'status']
    search_fields = ['user__username']

    inlines = [OrderItemInline]


# ==============================
# Review
# ==============================
@admin.register(ProductReview)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'date']
    list_filter = ['rating']
    search_fields = ['product__title', 'user__username']


# ==============================
# Wishlist
# ==============================
@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'product']
    search_fields = ['user__username', 'product__title']


# ==============================
# Address
# ==============================
@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['user', 'city', 'phone']
    search_fields = ['user__username', 'city']