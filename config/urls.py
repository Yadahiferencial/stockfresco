from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Here I say the home page is answered by the home function
    path('', views.home),
    # Here I say /receive/ is answered by the receive function
    path('receive/', views.receive),
    #here i say /products/ is answered by product_list
    path('products/', views.product_list),
    path('products/<int:product_id>/update/', views.product_update),
    path('products/<int:product_id>/delete/', views.product_delete),
    path('accounts/', include('django.contrib.auth.urls')),
]

