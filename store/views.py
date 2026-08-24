from django.shortcuts import render, redirect
from django.db import models

from .models import Product, Category, Order


def dashboard(request):
    return render(request, 'dashboard.html')


def products(request):
    products = Product.objects.all()

    return render(
        request,
        'products.html',
        {'products': products}
    )


def add_product(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        category = request.POST.get('category')
        stock = request.POST.get('stock')
        image = request.FILES.get('image')

        Product.objects.create(
            name=name,
            description=description,
            price=price,
            category=category,
            stock=stock,
            image=image
        )

        return redirect('products')

    return render(request, 'add-product.html')

def add_order(request):

    products = Product.objects.all()

    if request.method == 'POST':

        customer_name = request.POST.get('customer_name')

        product_id = request.POST.get('product')

        quantity = int(
            request.POST.get('quantity')
        )

        payment_status = request.POST.get(
            'payment_status'
        )

        order_status = request.POST.get(
            'order_status'
        )

        product = Product.objects.get(
            id=product_id
        )

        total_amount = product.price * quantity

        Order.objects.create(
            customer_name=customer_name,
            product=product,
            quantity=quantity,
            total_amount=total_amount,
            payment_status=payment_status,
            order_status=order_status
        )

        return redirect('orders')


    return render(
        request,
        'add-order.html',
        {
            'products': products
        }
    )


def edit_product(request, product_id):

    product = Product.objects.get(id=product_id)

    if request.method == 'POST':

        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.category = request.POST.get('category')
        product.stock = request.POST.get('stock')

        if request.FILES.get('image'):
            product.image = request.FILES.get('image')

        product.save()

        return redirect('products')

    return render(
        request,
        'edit-product.html',
        {'product': product}
    )


def delete_product(request, product_id):
    product = Product.objects.get(id=product_id)
    product.delete()
    return redirect('products')


def orders(request):

    orders = Order.objects.all().order_by('-created_at')

    search = request.GET.get('search', '')

    if search:

        orders = orders.filter(
            models.Q(customer_name__icontains=search) |
            models.Q(id__icontains=search)
        )

    total_orders = Order.objects.count()

    pending_orders = Order.objects.filter(
        order_status='Pending'
    ).count()

    processing_orders = Order.objects.filter(
        order_status='Processing'
    ).count()

    shipped_orders = Order.objects.filter(
        order_status='Shipped'
    ).count()

    delivered_orders = Order.objects.filter(
        order_status='Delivered'
    ).count()

    cancelled_orders = Order.objects.filter(
        order_status='Cancelled'
    ).count()

    return render(
        request,
        'orders.html',
        {
            'orders': orders,
            'search': search,
            'total_orders': total_orders,
            'pending_orders': pending_orders,
            'processing_orders': processing_orders,
            'shipped_orders': shipped_orders,
            'delivered_orders': delivered_orders,
            'cancelled_orders': cancelled_orders,
        }
    )

def order_details(request):
    return render(request, 'order-details.html')


def customers(request):
    return render(request, 'customers.html')


def customer_details(request):
    return render(request, 'customer-details.html')


def categories(request):

    categories = Category.objects.all()

    products = Product.objects.all()

    return render(
        request,
        'categories.html',
        {'categories': categories,
         'products': products
         }
    )


def add_category(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        description = request.POST.get('description')

        Category.objects.create(
            name=name,
            description=description
        )

        return redirect('categories')

    return render(request, 'add-category.html')


def edit_category(request, category_id):

    category = Category.objects.get(id=category_id)

    if request.method == 'POST':

        category.name = request.POST.get('name')
        category.description = request.POST.get('description')

        category.save()

        return redirect('categories')

    return render(
        request,
        'edit-category.html',
        {'category': category}
    )

def delete_category(request, category_id):

    category = Category.objects.get(id=category_id)

    category.delete()

    return redirect('categories')


def reviews(request):
    return render(request, 'reviews.html')


def settings(request):
    return render(request, 'settings.html')