from django.db import models


class User(models.Model):
    GENDER_CHOICES = (
        ('M', '男'),
        ('F', '女'),
    )
    ROLE_CHOICES = (
        ('0', '管理员'),
        ('1', '普通用户'),
    )
    STATUS_CHOICES = (
        ('0', '正常'),
        ('1', '封号'),
    )
    id = models.BigAutoField(primary_key=True)
    username = models.CharField(max_length=50, null=True)
    password = models.CharField(max_length=50, null=True)
    role = models.CharField(max_length=2, blank=True, null=True)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='0')
    nickname = models.CharField(blank=True, null=True, max_length=20)
    avatar = models.FileField(upload_to='avatar/', null=True)
    mobile = models.CharField(max_length=13, blank=True, null=True)
    email = models.CharField(max_length=50, blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True)
    description = models.TextField(max_length=200, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)
    score = models.IntegerField(default=0, blank=True, null=True)
    push_email = models.CharField(max_length=40, blank=True, null=True)
    push_switch = models.BooleanField(blank=True, null=True, default=False)
    admin_token = models.CharField(max_length=32, blank=True, null=True)
    token = models.CharField(max_length=32, blank=True, null=True)

    class Meta:
        db_table = "b_user"


class Tag(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=100, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_tag"


class Classification(models.Model):
    list_display = ("title", "id")
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=100, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = "b_classification"


class AgriculturalProduct(models.Model):
    """农产品模型（替换原Thing）"""
    STATUS_CHOICES = (('0', '上架'), ('1', '下架'))
    CATEGORY_CHOICES = (
        ('0', '果蔬类'), ('1', '粮油类'), ('2', '禽蛋类'),
        ('3', '水产类'), ('4', '生鲜肉类'), ('5', '其他')
    )
    id = models.BigAutoField(primary_key=True)
    product_name = models.CharField(max_length=100, verbose_name="农产品名称")  # 替换原title
    category = models.CharField(max_length=2, choices=CATEGORY_CHOICES, verbose_name="品类")
    origin = models.CharField(max_length=100, verbose_name="产地")  # 新增：农产品产地
    fresh_period = models.IntegerField(verbose_name="保鲜期(天)")  # 新增：保鲜期
    stock = models.IntegerField(default=0, verbose_name="库存数量")  # 替换原property
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="单价(元)")
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='0', verbose_name="状态")
    storage_addr = models.CharField(max_length=200, verbose_name="仓储地址")  # 新增：仓储地址
    remark = models.TextField(null=True, blank=True, verbose_name="备注")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        db_table = "b_agricultural_product"
        verbose_name = "农产品管理"
        verbose_name_plural = "农产品管理"

class Comment(models.Model):
    id = models.BigAutoField(primary_key=True)
    content = models.CharField(max_length=200, blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_comment')
    thing = models.ForeignKey(Thing, on_delete=models.CASCADE, null=True, related_name='thing_comment')
    comment_time = models.DateTimeField(auto_now_add=True, null=True)
    like_count = models.IntegerField(default=0)

    class Meta:
        db_table = "b_comment"


class Record(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_record')
    thing = models.ForeignKey(Thing, on_delete=models.CASCADE, null=True, related_name='thing_record')
    title = models.CharField(max_length=100, blank=True, null=True)
    classification = models.ForeignKey(Classification, on_delete=models.CASCADE, null=True,
                                       related_name='classification')
    record_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_record"


class LoginLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    username = models.CharField(max_length=50, blank=True, null=True)
    ip = models.CharField(max_length=100, blank=True, null=True)
    ua = models.CharField(max_length=200, blank=True, null=True)
    log_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_login_log"


class OpLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    re_ip = models.CharField(max_length=100, blank=True, null=True)
    re_time = models.DateTimeField(auto_now_add=True, null=True)
    re_url = models.CharField(max_length=200, blank=True, null=True)
    re_method = models.CharField(max_length=10, blank=True, null=True)
    re_content = models.CharField(max_length=200, blank=True, null=True)
    access_time = models.CharField(max_length=10, blank=True, null=True)

    class Meta:
        db_table = "b_op_log"


class ErrorLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    ip = models.CharField(max_length=100, blank=True, null=True)
    url = models.CharField(max_length=200, blank=True, null=True)
    method = models.CharField(max_length=10, blank=True, null=True)
    content = models.CharField(max_length=200, blank=True, null=True)
    log_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_error_log"


class Banner(models.Model):
    id = models.BigAutoField(primary_key=True)
    image = models.ImageField(upload_to='banner/', null=True)
    thing = models.ForeignKey(Thing, on_delete=models.CASCADE, null=True, related_name='thing_banner')
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_banner"


class Ad(models.Model):
    id = models.BigAutoField(primary_key=True)
    image = models.ImageField(upload_to='ad/', null=True)
    link = models.CharField(max_length=500, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_ad"


class Notice(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=100, blank=True, null=True)
    content = models.CharField(max_length=1000, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_notice"


class Address(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_address')
    name = models.CharField(max_length=100, blank=True, null=True)
    mobile = models.CharField(max_length=30, blank=True, null=True)
    desc = models.CharField(max_length=300, blank=True, null=True)
    default = models.BooleanField(blank=True, null=True, default=False)  # 是否默认地址
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_address"

class LogisticsOrder(models.Model):
    """物流订单模型"""
    ORDER_STATUS = (
        ('0', '待接单'), ('1', '已接单'), ('2', '仓储分拣'),
        ('3', '运输中'), ('4', '配送中'), ('5', '已完成'), ('6', '已取消')
    )
    id = models.BigAutoField(primary_key=True)
    order_no = models.CharField(max_length=32, unique=True, verbose_name="订单编号")  # 新增：订单编号
    product = models.ForeignKey(AgriculturalProduct, on_delete=models.CASCADE, verbose_name="关联农产品")
    user = models.ForeignKey('User', on_delete=models.CASCADE, verbose_name="下单用户")
    receiver_name = models.CharField(max_length=50, verbose_name="收件人")
    receiver_phone = models.CharField(max_length=13, verbose_name="收件人电话")
    receiver_addr = models.CharField(max_length=200, verbose_name="收件地址")
    quantity = models.IntegerField(verbose_name="发货数量")  # 新增：发货数量
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="订单总价")
    status = models.CharField(max_length=2, choices=ORDER_STATUS, default='0', verbose_name="订单状态")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "b_logistics_order"
        verbose_name = "物流订单"
        verbose_name_plural = "物流订单"

class LogisticsTrack(models.Model):
    """物流轨迹"""
    id = models.BigAutoField(primary_key=True)
    order = models.ForeignKey(LogisticsOrder, on_delete=models.CASCADE, verbose_name="关联订单")
    node = models.CharField(max_length=100, verbose_name="物流节点")  # 如：XX仓库、XX运输站、XX配送点
    status = models.CharField(max_length=50, verbose_name="节点状态")  # 如：分拣完成、装车出发、配送完成
    operator = models.CharField(max_length=50, verbose_name="操作人")
    operate_time = models.DateTimeField(auto_now_add=True, verbose_name="操作时间")
    remark = models.TextField(null=True, blank=True, verbose_name="备注")

    class Meta:
        db_table = "b_logistics_track"
        verbose_name = "物流轨迹"
        verbose_name_plural = "物流轨迹"