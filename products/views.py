from django.http import JsonResponse
from .models import Product
import json


def product_list(request):
    products = list(Product.objects.values())
    return JsonResponse(products, safe=False)


def product_detail(request, id):
    product = Product.objects.get(id=id)
    return JsonResponse({
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "quantity": product.quantity,
        "total_price": product.total_price()
    })


def create_product(request):
    data = json.loads(request.body)

    product = Product(
        name=data['name'],
        price=data['price'],
        quantity=data['quantity']
    )
    product.full_clean() 
    product.save()

    return JsonResponse({"message": "Created"})