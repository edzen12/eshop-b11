from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.base.urls')),
    path('cart/', include('apps.cart.urls')),
    path('category/', include('apps.category.urls')),
    path('contact/', include('apps.contact.urls')),
    path('order/', include('apps.order.urls')),
    path('product/', include('apps.product.urls')),
    path('users/', include('apps.users.urls')),
    path('wishlist/', include('apps.wishlist.urls')),
]
