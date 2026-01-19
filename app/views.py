from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Artisan, Product, GalleryImage, Order
from .forms import ProductForm, ArtisanForm, ContactForm
from django.contrib.auth import logout


def home(request):
    products = Product.objects.all()
    return render(request, 'app/home.html', {'products': products})

def logout_view(request):
    logout(request)
    return redirect('home')

def buy_now(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(request, 'buy.html', {
        'product': product
    })

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': 1
        }

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_view')
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        del cart[str(product_id)]
    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_view')
def cart_view(request):
    cart = request.session.get('cart', {})

    total = 0
    for item in cart.values():
        total += item['price'] * item['quantity']

    return render(request, 'app/cart.html', {
        'cart': cart,
        'total': total
    })
class AboutPageView(TemplateView):
    template_name = 'app/about.html'

def add_product(request, id):
    artisan = get_object_or_404(Artisan, id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.artisan = artisan
            product.save()
            return redirect('artisan_detail', id=artisan.id)
    else:
        form = ProductForm()

    return render(request, 'app/add_product.html', {
        'form': form,
        'artisan': artisan
    })
def artisan_gallery(request, id):
    artisan = get_object_or_404(Artisan, id=id)

    images = GalleryImage.objects.filter(artisan=artisan)

    return render(request, 'app/artisan_gallery.html', {
        'artisan': artisan,
        'images': images
    })
def edit_artisan(request, id):
    artisan = get_object_or_404(Artisan, id=id)

    if request.method == 'POST':
        form = ArtisanForm(request.POST, instance=artisan)
        if form.is_valid():
            form.save()
            return redirect('artisan_detail', id=artisan.id)
    else:
        form = ArtisanForm(instance=artisan)

    return render(request, 'app/edit_artisan.html', {
        'form': form,
        'artisan': artisan
    })

def cart_view(request):
    return render(request, 'app/cart.html')
def contact_artisan(request, id):
    artisan = get_object_or_404(Artisan, id=id)

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            return redirect('app/artisan_detail', id=artisan.id)
    else:
        form = ContactForm()

    return render(request, 'app/contact_artisan.html', {
        'form': form,
        'artisan': artisan
    })

def manage_orders(request, id):
    artisan = get_object_or_404(Artisan, id=id)

    orders = Order.objects.filter(artisan=artisan)

    return render(request, 'app/manage_orders.html', {
        'artisan': artisan,
        'orders': orders
    })
class ArtisanListView(LoginRequiredMixin, ListView):
    model = Artisan
    template_name = 'app/artisan_list.html'
    context_object_name = 'artisans'

    def get_queryset(self):
        q = self.request.GET.get('q', '')
        return Artisan.objects.filter(name__icontains=q)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        context['total_items'] = self.get_queryset().count()
        return context
class ArtisanDetailView(DetailView):
    model = Artisan
    context_object_name = 'artisan'
    template_name = 'app/artisan_detail.html'
class ArtisanCreateView(LoginRequiredMixin, CreateView):
    model = Artisan
    fields = ['name', 'bio', 'location']
    template_name = 'app/artisan_create.html'
    success_url = reverse_lazy('artisan_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
class ArtisanUpdateView(LoginRequiredMixin, UpdateView):
    model = Artisan
    fields = ['name', 'bio', 'location']
    template_name = 'app/artisan_update.html'
    success_url = reverse_lazy('artisan_list')
class ArtisanDeleteView(LoginRequiredMixin, DeleteView):
    model = Artisan
    template_name = 'app/artisan_delete.html'
    success_url = reverse_lazy('artisan_list')
