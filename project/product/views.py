from django.shortcuts import render
from .models import Product


from django.shortcuts import render, redirect
from .models import Product


def product_list(request):

    if request.method == "POST":

        name = request.POST.get("name")
        weight = request.POST.get("weight")
        price = request.POST.get("price")

        if name and weight and price:
            Product.objects.create(
                name=name,
                weight=weight,
                price=price
            )

            return redirect("product_list")

    products = Product.objects.all()

    return render(
        request,
        "products/product_list.html",
        {"products": products}
    )