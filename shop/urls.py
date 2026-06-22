from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import *

urlpatterns = [
    path('', home_view, name='home'),
    path('women/', women_view, name='women'),
    path('men/', men_view, name='men'),
    path('kids/', kids_view, name='kids'),
    path('accessories/', accessories_view, name='accessories'),
    path('brand/', brand_view, name='brand'),
    path('sale/', sale_view, name='sale'),
    path('cart/', cart_detail_view, name='cart_detail'),  # <--- Shu qator yetishmayotgan edi!
    path('contact/', contact_view, name='contact'),
    path('pages/', pages_view, name='pages'),
    path('products/', product_list_view, name='product_list'),
    path('category/<slug:slug>/', category_products_view, name='category_products'),
    path('blog/', blog_view, name='blog'),
    path('blog/<int:pk>/', blog_detail_view, name='blog_detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)