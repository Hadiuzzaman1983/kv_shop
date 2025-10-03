from django.shortcuts import get_object_or_404, redirect
from django.views.generic import (
TemplateView, ListView, DetailView, FormView, View
)
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from .models import Product, Category, Order, OrderItem
from .forms import SignUpForm, CheckoutForm
from .utils import add_to_cart, remove_from_cart, clear_cart, get_cart
from django.views import View
from .cart import Cart
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.core.mail import send_mail
from .forms import ContactForm

class HomeView(TemplateView):
    template_name = 'shop/home.html'

class AboutView(TemplateView):
    template_name = 'shop/about.html'

class ContactView(FormView):
    template_name = "shop/contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("contact")

    def form_valid(self, form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        message = form.cleaned_data['message']

        subject = f"📩 নতুন যোগাযোগ - {name}"
        full_message = f"প্রেরক: {name}\nইমেইল: {email}\n\nবার্তা:\n{message}"

        send_mail(
            subject,
            full_message,
            "kopotakkhovalley@gmail.com",      # sender
            ["kopotakkhovalley@gmail.com"],    # receiver
            fail_silently=False,
        )

        messages.success(self.request, "✅ আপনার বার্তা সফলভাবে পাঠানো হয়েছে!")
        return super().form_valid(form)


class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")   # সাইনআপের পর লগইন পেজে যাবে

class ProductListView(ListView):
    model = Product
    paginate_by = 12
    template_name = 'shop/product_list.html'

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True)
        category_slug = self.request.GET.get('category')
        q = self.request.GET.get('q')
        if category_slug:
            qs = qs.filter(category__slug=category_slug)
        if q:
            qs = qs.filter(name__icontains=q)
        return qs.select_related('category')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = Category.objects.all()
        ctx['current_category'] = self.request.GET.get('category', '')
        ctx['q'] = self.request.GET.get('q', '')
        return ctx


class ProductDetailView(DetailView):
    model = Product
    template_name = 'shop/product_detail.html'
    context_object_name = 'product'
    slug_field = 'slug'         # model-এর slug field
    slug_url_kwarg = 'slug'     # URL থেকে slug নেবে


class CartAddView(View):
    def post(self, request, *args, **kwargs):
        pid = request.POST.get('product_id')
        qty = request.POST.get('qty', 1)
        add_to_cart(request, pid, qty)
        messages.success(request, 'পণ্যটি কার্টে যোগ হয়েছে!')
        return redirect('shop:cart')


class CartView(TemplateView):
    template_name = 'shop/cart.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        cart = get_cart(self.request)
        items = []
        total = 0

class AddToCartView(View):
    def get(self, request, pk):
        cart = Cart(request)
        product = get_object_or_404(Product, pk=pk)
        cart.add(product=product, quantity=1)  # প্রতি বার ১ করে add করবে
        messages.success(request, f"✅ {product.name} কার্টে যুক্ত হয়েছে।")
        return redirect("shop:cart")


class RemoveFromCartView(View):
    def get(self, request, pk):
        cart = Cart(request)
        product = get_object_or_404(Product, pk=pk)
        cart.remove(product)
        messages.warning(request, f"❌ {product.name} কার্ট থেকে মুছে ফেলা হয়েছে।")
        return redirect("shop:cart")

class CheckoutView(FormView):
    template_name = "shop/checkout.html"
    form_class = CheckoutForm
    success_url = reverse_lazy("shop:home")

    def form_valid(self, form):
        cart = Cart(self.request)
        if not cart:
            messages.error(self.request, "আপনার কার্ট খালি আছে।")
            return super().form_invalid(form)

        # এখানে চাইলে Order model এ অর্ডার সেভ করতে পারো
        # order = Order.objects.create(user=self.request.user, **form.cleaned_data)
        # for item in cart:
        #     OrderItem.objects.create(order=order, product=item['product'], quantity=item['quantity'])

        # কার্ট খালি করা
        cart.clear()

        messages.success(self.request, "✅ আপনার অর্ডার সফলভাবে সম্পন্ন হয়েছে!")
        return super().form_valid(form)
