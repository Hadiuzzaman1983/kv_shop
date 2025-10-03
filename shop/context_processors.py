from .utils import get_cart

def cart_context(request):
    cart = get_cart(request)
    count = sum(cart.values())
    return {"cart_count": count}