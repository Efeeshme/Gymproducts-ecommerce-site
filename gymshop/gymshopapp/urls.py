from django.urls import path
from . import views

app_name = "gymshopapp"

urlpatterns = [
    path("",views.home,name="home"),
    path("signup/",views.SignUp.as_view(),name="signup"),
    path("listproduct/",views.list_product,name="listproduct"),
    path("detailedlistproduct/<int:pk>/",views.detailed_list_product,name="detailedlistproduct"),
    path("viewcart/",views.view_cart,name="viewcart"),
    path("addtocart/<int:product_id>/",views.add_to_cart,name="addtocart"),
    path("deleteproduct/<int:cart_id>/",views.delete_product,name="deleteproduct")
]