from rest_framework.decorators import api_view, authentication_classes
from myapp.handler import APIResponse
from myapp.models import LogisticsOrder, AgriculturalProduct
from myapp.serializers import LogisticsOrderSerializer
from myapp.auth.authentication import AdminTokenAuthtication
import uuid

# 订单列表查询
@api_view(['GET'])
@authentication_classes([AdminTokenAuthtication])
def list_api(request):
    keyword = request.GET.get('keyword', '')
    status = request.GET.get('status', '')
    filters = {}
    if keyword:
        filters['product__product_name__icontains'] = keyword
    if status:
        filters['status'] = status
    orders = LogisticsOrder.objects.filter(**filters).order_by('-create_time')
    serializer = LogisticsOrderSerializer(orders, many=True)
    return APIResponse(code=0, msg='查询成功', data=serializer.data)

# 生成订单（自动生成订单编号）
@api_view(['POST'])
@authentication_classes([AdminTokenAuthtication])
def create(request):
    data = request.data.copy()
    # 生成唯一订单编号
    data['order_no'] = f"WL{uuid.uuid4().hex[:8].upper()}"
    # 计算总价（单价*数量）
    product = AgriculturalProduct.objects.get(pk=data['product'])
    data['total_price'] = product.price * int(data['quantity'])
    serializer = LogisticsOrderSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return APIResponse(code=0, msg='订单创建成功', data=serializer.data)
    return APIResponse(code=1, msg='参数错误', data=serializer.errors)

# 更新订单状态
@api_view(['POST'])
@authentication_classes([AdminTokenAuthtication])
def update_status(request):
    pk = request.GET.get('id', -1)
    status = request.data.get('status', '')
    try:
        order = LogisticsOrder.objects.get(pk=pk)
        order.status = status
        order.save()
        return APIResponse(code=0, msg='状态更新成功')
    except LogisticsOrder.DoesNotExist:
        return APIResponse(code=1, msg='订单不存在')