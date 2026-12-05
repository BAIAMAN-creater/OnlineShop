from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProductForm
from .models import Product


def product_list(request):
    products = Product.objects.filter(is_active=True).select_related("category", "seller")
    return render(request, "catalog/product_list.html", {"products": products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    return render(request, "catalog/product_detail.html", {"product": product})


@login_required
def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            return redirect("catalog:my_products")
    else:
        form = ProductForm()
    return render(request, "catalog/product_form.html", {"form": form, "title": "Новый товар"})


@login_required
def my_products(request):
    products = Product.objects.filter(seller=request.user)
    return render(request, "catalog/my_products.html", {"products": products})


@login_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk, seller=request.user)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect("catalog:my_products")
    else:
        form = ProductForm(instance=product)
    return render(request, "catalog/product_form.html", {"form": form, "title": "Редактировать товар"})


@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk, seller=request.user)
    if request.method == "POST":
        product.delete()
        return redirect("catalog:my_products")
    return render(request, "catalog/product_confirm_delete.html", {"product": product})