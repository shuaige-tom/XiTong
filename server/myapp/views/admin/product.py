from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def list_api(request):
    return Response({
        "code": 0,
        "msg": "查询成功",
        "data": []
    })

@api_view(['POST'])
def create_or_update(request):
    return Response({
        "code": 0,
        "msg": "操作成功",
        "data": request.data
    })

@api_view(['POST'])
def delete(request):
    return Response({
        "code": 0,
        "msg": "删除成功",
        "data": None
    })