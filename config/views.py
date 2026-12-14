from django.shortcuts import render, redirect
from datetime import datetime
from django.http import HttpResponse
from inventory.models import Product


def home(request):
	current_time = datetime.now().strftime("%H:%M:%S")
	return HttpResponse("Hello from Django. It is " + current_time)


def receive(request):
	print("GET data: ", request.GET)
	product = request.GET.get("product", "nothing")
	return HttpResponse("Received: " + product)

#here i show all the products saved in the database
def product_list(request):
	if request.method == "POST":
		name = request.POST.get("product", "").strip()
		if name:
			Product.objects.create(name=name)
		return redirect("/products/")
	#here i ask the db for all the products
	products = Product.objects.all()
	#here i  fill the template with the productss and send the HTML
	return render(request, "inventory/product_list.html", {"products": products})

