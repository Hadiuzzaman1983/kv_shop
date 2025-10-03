def get_cart(request):
    return request.session.setdefault('cart', {})

def save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True

def add_to_cart(request, product_id, qty=1):
    cart = get_cart(request)
    cart[str(product_id)] = cart.get(str(product_id), 0) + int(qty)
    save_cart(request, cart)

def remove_from_cart(request, product_id):
    cart = get_cart(request)
    cart.pop(str(product_id), None)
    save_cart(request, cart)


def clear_cart(request):
    save_cart(request, {})