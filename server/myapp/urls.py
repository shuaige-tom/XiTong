from django.urls import path
from .views.admin import product, logistics_order

# 农产品接口路由
urlpatterns = [
    # 农产品相关
    path('product/list', product.list_api),
    path('product/save', product.create_or_update),
    path('product/delete', product.delete),

    # 物流订单相关（方法名和logistics_order.py里一致）
    path('logistics/order/list', logistics_order.list_api),
    path('logistics/order/create', logistics_order.create_or_update),
    path('logistics/order/delete', logistics_order.delete),
]