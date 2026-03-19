from django.contrib import admin
from myapp.models import (
    User, AgriculturalProduct, LogisticsOrder, LogisticsTrack
)

# 注册用户模型
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_name', 'nick_name', 'phone', 'status', 'create_time')
    search_fields = ('user_name', 'phone')
    list_filter = ('status', 'sex')

# 注册农产品模型
@admin.register(AgriculturalProduct)
class AgriculturalProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'product_name', 'category', 'origin', 'price', 'stock', 'status', 'create_time')
    search_fields = ('product_name', 'origin')
    list_filter = ('category', 'status')

# 注册物流订单模型
@admin.register(LogisticsOrder)
class LogisticsOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'order_no', 'product', 'total_price', 'status', 'receiver', 'create_time')
    search_fields = ('order_no', 'receiver', 'receiver_phone')
    list_filter = ('status',)

# 注册物流轨迹模型
@admin.register(LogisticsTrack)
class LogisticsTrackAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'location', 'operate_time')
    search_fields = ('order__order_no', 'location')