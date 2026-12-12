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
	#here i ask the db for all the products
	products = Product.objects.all()
	#here i  collect the names in a list
	names = []
	for product in products:
		names.append(product.name)
	#here i join the names into one text, separated by commas
	return HttpResponse("Products: " + ", ".join(names))
