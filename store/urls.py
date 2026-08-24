from django.urls import path
from . import views


urlpatterns = [

    path('', views.dashboard, name='dashboard'),

    path('products/', views.products, name='products'),

    path('add-product/', views.add_product, name='add_product'),

    path(
    'edit-product/<int:product_id>/',
    views.edit_product,
    name='edit_product'
    ),

    path(
    'delete-product/<int:product_id>/',
    views.delete_product,
    name='delete_product'
    ),

    path('orders/', views.orders, name='orders'),

    path('order-details/', views.order_details, name='order_details'),

    path(
    'add-order/',
    views.add_order,
    name='add_order'
),

    path('customers/', views.customers, name='customers'),

    path('customer-details/', views.customer_details, name='customer_details'),

    path('categories/', views.categories, name='categories'),

    path('add-category/', views.add_category, name='add_category'),

    path(
    'edit-category/<int:category_id>/',
    views.edit_category,
    name='edit_category'
),

    path('delete-category/<int:category_id>/', views.delete_category, name='delete_category'),

    path('reviews/', views.reviews, name='reviews'),

    path('settings/', views.settings, name='settings'),

]