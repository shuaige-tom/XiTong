from rest_framework.decorators import api_view, authentication_classes
from myapp.handler import APIResponse
from myapp.models import LogisticsTrack
from myapp.serializers import LogisticsTrackSerializer
from myapp.auth.authentication import AdminTokenAuthtication

# 新增轨迹
@api_view(['POST'])
@authentication_classes([AdminTokenAuthtication])
def create(request):
    serializer = LogisticsTrackSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return APIResponse(code=0, msg='轨迹添加成功', data=serializer.data)
    return APIResponse(code=1, msg='参数错误', data=serializer.errors)

# 查询订单轨迹
@api_view(['GET'])
@authentication_classes([AdminTokenAuthtication])
def get_by_order(request):
    order_id = request.GET.get('order_id', -1)
    tracks = LogisticsTrack.objects.filter(order_id=order_id).order_by('-operate_time')
    serializer = LogisticsTrackSerializer(tracks, many=True)
    return APIResponse(code=0, msg='查询成功', data=serializer.data)