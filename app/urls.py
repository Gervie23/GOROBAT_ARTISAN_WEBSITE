from django.urls import path
from . import views
from .views import (
    home, AboutPageView,
    ArtisanListView, ArtisanDetailView,
    ArtisanCreateView, ArtisanUpdateView, ArtisanDeleteView
)

urlpatterns = [
    path('', home, name='home'),
    path('about/', AboutPageView.as_view(), name='about'),

    path('cart/', views.cart_view, name='cart'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),

    path('buy/<int:product_id>/', views.buy_now, name='buy_now'),

    path('artisans/', ArtisanListView.as_view(), name='artisan_list'),
    path('artisans/<int:pk>/', ArtisanDetailView.as_view(), name='artisan_detail'),
    path('artisans/create/', ArtisanCreateView.as_view(), name='artisan_create'),
    path('artisans/<int:pk>/update/', ArtisanUpdateView.as_view(), name='artisan_update'),
    path('artisans/<int:pk>/delete/', ArtisanDeleteView.as_view(), name='artisan_delete'),
path('logout/', views.logout_view, name='logout'),

    path('artisan/<int:id>/add-product/', views.add_product, name='add_product'),
    path('artisan/<int:id>/gallery/', views.artisan_gallery, name='artisan_gallery'),
    path('artisan/<int:id>/edit/', views.edit_artisan, name='edit_artisan'),
    path('artisan/<int:id>/contact/', views.contact_artisan, name='contact_artisan'),
    path('artisan/<int:id>/orders/', views.manage_orders, name='manage_orders'),
]
