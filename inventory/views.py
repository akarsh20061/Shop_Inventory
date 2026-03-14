from django.shortcuts import render, redirect, get_object_or_404
from .forms import ProductForm

from django.shortcuts import render
from .models import Product

def home(request):
    products = Product.objects.all()  # Database se saara saman nikaala
    return render(request, 'index.html', {'products': products})

    # Stock Update karne ka logic
def update_product(request, pk):
    # Database se item dhundo, agar nahi mila toh 404 error do
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        # Agar user ne form bhar ke submit kiya hai
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save() # Save kar do
            return redirect('home') # Wapas home page par bhej do
    else:
        # Agar page bas khola hai (form dikhana hai)
        form = ProductForm(instance=product)

    return render(request, 'update.html', {'form': form})

    # Naya Product Add karne ka logic
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save() # Naya item database me save ho jayega
            return redirect('home') # Wapas home page par
    else:
        form = ProductForm()

    return render(request, 'add.html', {'form': form})