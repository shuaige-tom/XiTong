from rest_framework.decorators import api_view, authentication_classes
from myapp.handler import APIResponse
from myapp.models import AgriculturalProduct
from myapp.serializers import AgriculturalProductSerializer
from myapp.auth.authentication import AdminTokenAuthtication

# 农产品列表查询
@api_view(['GET'])
@authentication_classes([AdminTokenAuthtication])
def list_api(request):
    keyword = request.GET.get('keyword', '')
    products = AgriculturalProduct.objects.filter(product_name__icontains=keyword).order_by('-create_time')
    serializer = AgriculturalProductSerializer(products, many=True)
    return APIResponse(code=0, msg='查询成功', data=serializer.data)

# 农产品新增/编辑
@api_view(['POST'])
@authentication_classes([AdminTokenAuthtication])
def create_or_update(request):
    pk = request.data.get('id', -1)
    try:
        # 编辑
        if pk != -1:
            product = AgriculturalProduct.objects.get(pk=pk)
            serializer = AgriculturalProductSerializer(product, data=request.data)
        # 新增
        else:
            serializer = AgriculturalProductSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return APIResponse(code=0, msg='操作成功', data=serializer.data)
        return APIResponse(code=1, msg='参数错误', data=serializer.errors)
    except AgriculturalProduct.DoesNotExist:
        return APIResponse(code=1, msg='农产品不存在')

# 农产品删除
@api_view(['POST'])
@authentication_classes([AdminTokenAuthtication])
def delete(request):
    pk = request.GET.get('id', -1)
    try:
        product = AgriculturalProduct.objects.get(pk=pk)
        product.delete()
        return APIResponse(code=0, msg='删除成功')
    except AgriculturalProduct.DoesNotExist:
        return APIResponse(code=1, msg='农产品不存在')