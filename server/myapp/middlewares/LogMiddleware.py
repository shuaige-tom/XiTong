import time
from django.utils.deprecation import MiddlewareMixin
from myapp.models import OperateLog
from myapp.serializers import OperateLogSerializer
from myapp import utils

class LogMiddleware(MiddlewareMixin):
    """操作日志中间件（答辩级规范实现）"""
    def __init__(self, get_response=None):
        self.get_response = get_response
        self.start_time = None
        self.data = {}

    def process_request(self, request):
        self.start_time = time.time()
        # 记录请求信息
        self.data = {
            'user_name': request.user.user_name if hasattr(request.user, 'user_name') else '匿名用户',
            'module': request.path,
            'ip': utils.get_ip(request),
            'address': utils.get_address_by_ip(self.data['ip']),
            'operate_time': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()),
            'content': f"请求方式：{request.method}，请求URL：{request.path}，请求参数：{request.GET if request.method == 'GET' else request.POST}"
        }
        return None

    def process_response(self, request, response):
        # 记录响应耗时
        self.data['content'] += f"，响应耗时：{round(time.time() - self.start_time, 2)}秒"
        # 保存日志到数据库
        serializer = OperateLogSerializer(data=self.data)
        if serializer.is_valid():
            serializer.save()
        return response