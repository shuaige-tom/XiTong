from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from myapp.models import User

class AdminTokenAuthtication(BaseAuthentication):
    """管理员Token鉴权类（规范实现）"""
    def authenticate(self, request):
        # 兼容Authorization和AdminToken两种请求头
        token = request.META.get('HTTP_ADMINTOKEN') or request.META.get('HTTP_AUTHORIZATION', '').replace('Bearer ', '')
        if not token:
            raise AuthenticationFailed('请先登录，未检测到鉴权Token')

        try:
            user = User.objects.get(admin_token=token, status=1)
            return (user, token)
        except User.DoesNotExist:
            raise AuthenticationFailed('Token无效或用户已禁用，请重新登录')