from django.shortcuts import render
from .models import Product, Box


def create_order(request):
    products = Product.objects.all()

    recommended_box = None
    total_quantity = 0
    total_cost = 0

    if request.method == "POST":

        total_weight = 0
        required_length = 0
        required_width = 0
        required_height = 0

        for product in products:
            quantity = int(request.POST.get(f"product_{product.id}", 0))
            print("quantity:", quantity)
    
            if quantity > 0:
                total_quantity += quantity
                print("total_quantity:", total_quantity)

                total_weight += product.weight * quantity
                required_length += product.length * quantity
                required_width = max(required_width, product.width)
                required_height = max(required_height, product.height)

        boxes = Box.objects.order_by("cost")

        for box in boxes:
            if (
                total_weight <= box.max_weight
                and required_length <= box.length
                and required_width <= box.width
                and required_height <= box.height
            ):
                recommended_box = box
                total_cost = box.cost*total_quantity
                break

    print("totallllll", total_quantity)
    print("total_cost:", total_cost)
    return render(
        request,
        "create_order.html",
        {
            "products": products,
            "recommended_box": recommended_box,
            "total_quantity": total_quantity,
            "total_cost": total_cost,
        },
    )