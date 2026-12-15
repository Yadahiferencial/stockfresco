from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from inventory.models import Product


# Here I send the home page to the product list
def home(request):
    return redirect("/products/")


#here i show all the products saved in the database
def product_list(request):
    if request.method == "POST":
        # Here I only let logged-in users create products
        if not request.user.is_authenticated:
            return redirect("/accounts/login/")
        name = request.POST.get("product", "").strip()
        if name:
            Product.objects.create(name=name)
        return redirect("/products/")
    #here i ask the db for all the products
    products = Product.objects.all()
    #here i  fill the template with the productss and send the HTML
    return render(request, "inventory/product_list.html", {"products": products})


@login_required
def product_update(request, product_id):
    if request.method == "POST":
        product = get_object_or_404(Product, id=product_id)
        quantity = request.POST.get("quantity", "")
        if quantity.isdigit():
            product.quantity = int(quantity)
            product.save()
    return redirect("/products/")


@login_required
def product_delete(request, product_id):
    if request.method == "POST":
        product = get_object_or_404(Product, id=product_id)
        product.delete()
    return redirect("/products/")