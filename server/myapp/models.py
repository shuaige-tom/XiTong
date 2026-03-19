from django.db import models

class User(models.Model):
    """用户模型（含管理员鉴权）"""
    SEX_CHOICES = (('0', '女'), ('1', '男'), ('2', '未知'))
    user_name = models.CharField(max_length=32, verbose_name="用户名")
    nick_name = models.CharField(max_length=32, null=True, blank=True, verbose_name="昵称")
    password = models.CharField(max_length=128, verbose_name="密码")
    phone = models.CharField(max_length=11, null=True, blank=True, verbose_name="手机号")
    email = models.EmailField(null=True, blank=True, verbose_name="邮箱")
    sex = models.CharField(max_length=1, choices=SEX_CHOICES, default='2', verbose_name="性别")
    avatar = models.CharField(max_length=255, null=True, blank=True, verbose_name="头像")
    status = models.IntegerField(default=1, verbose_name="状态：1正常 0禁用")
    admin_token = models.CharField(max_length=128, null=True, blank=True, verbose_name="管理员token")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "b_user"
        verbose_name = "用户管理"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.user_name

class AgriculturalProduct(models.Model):
    """农产品模型"""
    CATEGORY_CHOICES = (('0', '果蔬类'), ('1', '粮油类'), ('2', '生鲜类'))
    product_name = models.CharField(max_length=64, verbose_name="农产品名称")
    category = models.CharField(max_length=1, choices=CATEGORY_CHOICES, default='0', verbose_name="品类")
    origin = models.CharField(max_length=64, verbose_name="产地")
    fresh_period = models.IntegerField(verbose_name="保鲜期（天）")
    stock = models.IntegerField(verbose_name="库存")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="单价（元）")
    status = models.CharField(max_length=1, choices=(('0', '上架'), ('1', '下架')), default='0', verbose_name="状态")
    storage_addr = models.CharField(max_length=128, verbose_name="仓储地址")
    remark = models.TextField(null=True, blank=True, verbose_name="备注")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        db_table = "b_agricultural_product"
        verbose_name = "农产品管理"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.product_name

class LogisticsOrder(models.Model):
    """物流订单模型"""
    STATUS_CHOICES = (
        ('0', '待发货'), ('1', '已发货'), ('2', '运输中'),
        ('3', '待签收'), ('4', '已签收'), ('5', '已取消')
    )
    order_no = models.CharField(max_length=32, unique=True, verbose_name="订单编号")
    product = models.ForeignKey(AgriculturalProduct, on_delete=models.CASCADE, verbose_name="关联农产品")
    quantity = models.IntegerField(verbose_name="数量")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="总价")
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='0', verbose_name="订单状态")
    receiver = models.CharField(max_length=32, verbose_name="收货人")
    receiver_phone = models.CharField(max_length=11, verbose_name="收货人电话")
    receiver_addr = models.CharField(max_length=256, verbose_name="收货地址")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        db_table = "b_logistics_order"
        verbose_name = "物流订单管理"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.order_no

class LogisticsTrack(models.Model):
    """物流轨迹模型"""
    order = models.ForeignKey(LogisticsOrder, on_delete=models.CASCADE, verbose_name="关联订单")
    location = models.CharField(max_length=64, verbose_name="当前位置")
    description = models.CharField(max_length=256, verbose_name="轨迹描述")
    operate_time = models.DateTimeField(auto_now_add=True, verbose_name="轨迹时间")

    class Meta:
        db_table = "b_logistics_track"
        verbose_name = "物流轨迹管理"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{self.order.order_no}-{self.location}"