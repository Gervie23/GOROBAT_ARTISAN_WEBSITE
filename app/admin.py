from django.contrib import admin
from .models import (Artisan, Product, Order, GalleryImage,Cart
                    )

admin.site.register(Artisan)
admin.site.register(Product)
admin.site.register(GalleryImage)
admin.site.register(Order)
admin.site.register(Cart)
