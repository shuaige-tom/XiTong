from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# 主路由配置
urlpatterns = [
    path('admin/', admin.site.urls),
    # 挂载myapp的接口路由
    path('myapp/', include('myapp.urls')),
]

# 仅在DEBUG模式下配置媒体文件路由（避免MEDIA_URL报错）
if hasattr(settings, 'MEDIA_URL'):
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)