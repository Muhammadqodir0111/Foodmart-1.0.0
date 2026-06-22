from django.shortcuts import render, get_object_or_404
from .models import Category, Product, BlogPost

def home_view(request):
    categories = Category.objects.all()
    trending_products = Product.objects.filter(is_trending=True)
    best_sellers = Product.objects.filter(is_best_seller=True)
    blogs = BlogPost.objects.all().order_by('-created_at')[:3]
    
    context = {
        'categories': categories,
        'trending_products': trending_products,
        'best_sellers': best_sellers,
        'blogs': blogs
    }
    return render(request, 'index.html', context)

def women_view(request):
    categories = Category.objects.all()
    products = Product.objects.filter(category__slug='ayollar')
    return render(request, 'women.html', {'categories': categories, 'products': products})

def men_view(request):
    categories = Category.objects.all()
    products = Product.objects.filter(category__slug='erkaklar')
    return render(request, 'men.html', {'categories': categories, 'products': products})

def kids_view(request):
    categories = Category.objects.all()
    products = Product.objects.filter(category__slug='bolalar')
    return render(request, 'kids.html', {'categories': categories, 'products': products})

def accessories_view(request):
    categories = Category.objects.all()
    products = Product.objects.filter(category__slug='aksessuarlar')
    return render(request, 'accessories.html', {'categories': categories, 'products': products})

def brand_view(request):
    categories = Category.objects.all()
    return render(request, 'brand.html', {'categories': categories})

def sale_view(request):
    categories = Category.objects.all()
    products = Product.objects.filter(discount__gt=0)
    return render(request, 'sale.html', {'categories': categories, 'products': products})

def blog_view(request):
    categories = Category.objects.all()
    blogs = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'blog.html', {'categories': categories, 'blogs': blogs})

def blog_detail_view(request, pk):
    categories = Category.objects.all()
    blog = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'blog_detail.html', {'categories': categories, 'blog': blog})

def cart_detail_view(request):
    categories = Category.objects.all()
    return render(request, 'cart_detail.html', {'categories': categories})

def contact_view(request):
    categories = Category.objects.all()
    return render(request, 'contact.html', {'categories': categories})

def category_products_view(request, slug):
    categories = Category.objects.all()
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category)
    
    context = {
        'categories': categories,
        'category': category,
        'products': products
    }
    return render(request, 'category_products.html', context)

def pages_view(request):
    categories = Category.objects.all()
    return render(request, 'pages.html', {'categories': categories})

def product_list_view(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    return render(request, 'product_list.html', {'categories': categories, 'products': products})

