from rest_framework import serializers
from myapp.models import AgriculturalProduct, LogisticsOrder, LogisticsTrack, User

# 农产品序列化器
class AgriculturalProductSerializer(serializers.ModelSerializer):
    # 显示中文名称（如：果蔬类、上架）
    category_text = serializers.CharField(source='get_category_display', read_only=True)
    status_text = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = AgriculturalProduct
        fields = "__all__"

# 物流订单序列化器
class LogisticsOrderSerializer(serializers.ModelSerializer):
    status_text = serializers.CharField(source='get_status_display', read_only=True)
    product_name = serializers.CharField(source='product.product_name', read_only=True)

    class Meta:
        model = LogisticsOrder
        fields = "__all__"

# 物流轨迹序列化器
class LogisticsTrackSerializer(serializers.ModelSerializer):
    class Meta:
        model = LogisticsTrack
        fields = "__all__"

# 用户序列化器
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"