from django.contrib import admin
from .models import Category, Product, BlogPost

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ['name', 'slug']
    search_fields = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'discount', 'is_trending', 'is_best_seller']
    list_filter = ['category', 'is_trending', 'is_best_seller']
    search_fields = ['name', 'category__name']
    list_editable = ['price', 'discount', 'is_trending', 'is_best_seller']

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'category_name', 'created_at']
    list_filter = ['created_at', 'category_name']
    search_fields = ['title', 'content']