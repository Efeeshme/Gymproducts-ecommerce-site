from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse,reverse_lazy
from django.http import HttpResponse
from . import models
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic.edit import CreateView
from .models import Cart,Product
from django.contrib import messages




# Create your views here.
@login_required(login_url='/login/')
def home(request):
    return render(request, "gymshopapp/home.html")

@login_required(login_url='/login/')
def list_product(request):
    Products = models.Product.objects.all()
    return render(request, "gymshopapp/listproduct.html",{"products" : Products})

@login_required(login_url='/login/')
def detailed_list_product(request,pk):
    product = models.Product.objects.get(pk=pk)
    return render(request, "gymshopapp/detailedlistproduct.html",{"product": product})

@login_required(login_url='/login/')
def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    total_price = sum(item.product.price * item.quantity for item in cart_items)
    return render(request, "gymshopapp/cartview.html", {"cart_items":cart_items,"total_price":total_price})

@login_required(login_url='/login/')
def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    cart_item, created = Cart.objects.get_or_create(user=request.user, product=product)

    qty = int(request.POST.get("quantity", 1))
    cart_item.quantity += max(1, qty)           
    cart_item.save()
    return redirect("gymshopapp:viewcart")


@login_required(login_url='/login/')
def delete_product(request, cart_id):
    cart_item = Cart.objects.get(id=cart_id)
    cart_item.delete()

    return redirect("gymshopapp:viewcart")


class SignUp(CreateView):
    form_class = UserCreationForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")        











    













