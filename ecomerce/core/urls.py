from django.contrib import admin
from django.urls import path
from core import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('catigory/', views.category_list_view, name='catigory'),
    path('catigory/<cid>/', views.category_Product_list_view, name='catigocategory_Product_list_viewry'),

    path('products/', views.product_list_view, name='product'),
    path('products/<pid>/', views.product_ditail_view, name='product_detail'),

]