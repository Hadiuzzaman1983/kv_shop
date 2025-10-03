from django.urls import path
from . import views



urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("product-list", views.ProductListView.as_view(), name="product_list"),
    path('product/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path("cart/", views.CartView.as_view(), name="cart"),
    path("cart/add/<int:pk>/", views.AddToCartView.as_view(), name="add_to_cart"),
    path("cart/remove/<int:pk>/", views.RemoveFromCartView.as_view(), name="remove_from_cart"),
    path("checkout/", views.CheckoutView.as_view(), name="checkout"),
]