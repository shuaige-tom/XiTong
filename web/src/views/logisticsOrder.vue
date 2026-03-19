<template>
  <div class="page-view">
    <a-button type="primary" @click="handleAdd" style="margin-bottom: 16px">新增物流订单</a-button>
    <a-select v-model:value="data.status" style="width: 200px; margin-bottom: 16px" placeholder="订单状态筛选">
      <a-select-option value="">全部</a-select-option>
      <a-select-option value="0">待接单</a-select-option>
      <a-select-option value="1">已接单</a-select-option>
      <a-select-option value="2">仓储分拣</a-select-option>
      <a-select-option value="3">运输中</a-select-option>
      <a-select-option value="4">配送中</a-select-option>
      <a-select-option value="5">已完成</a-select-option>
      <a-select-option value="6">已取消</a-select-option>
    </a-select>
    <a-table
      :loading="data.loading"
      :columns="columns"
      :data-source="data.dataList"
      rowKey="id"
    >
      <template #bodyCell="{ column, record }">
        <template v-if="column.key === 'status'">
          <a-tag :color="getStatusColor(record.status)">{{ record.status_text }}</a-tag>
        </template>
        <template v-if="column.key === 'action'">
          <a-button type="link" @click="handleUpdateStatus(record)">更新状态</a-button>
          <a-button type="link" @click="handleViewTrack(record)">查看轨迹</a-button>
        </template>
      </template>
    </a-table>

    <!-- 新增订单弹窗 -->
    <a-modal v-model:open="modal.visible" :title="modal.title" @ok="handleSaveOrder">
      <a-form :model="modal.form" :rules="modal.rules" ref="formRef">
        <a-form-item label="农产品" name="product">
          <a-select v-model:value="modal.form.product">
            <a-select-option v-for="item in productList" :key="item.id" :value="item.id">
              {{ item.product_name }} ({{ item.price }}元/单位)
            </a-select-option>
          </a-select>
        </a-form-item>
        <a-form-item label="下单用户" name="user">
          <a-input v-model:value="modal.form.user" placeholder="用户ID" />
        </a-form-item>
        <a-form-item label="收件人" name="receiver_name">
          <a-input v-model:value="modal.form.receiver_name" />
        </a-form-item>
        <a-form-item label="收件人电话" name="receiver_phone">
          <a-input v-model:value="modal.form.receiver_phone" />
        </a-form-item>
        <a-form-item label="收件地址" name="receiver_addr">
          <a-input v-model:value="modal.form.receiver_addr" />
        </a-form-item>
        <a-form-item label="发货数量" name="quantity">
          <a-input-number v-model:value="modal.form.quantity" />
        </a-form-item>
      </a-form>
    </a-modal>

    <!-- 更新状态弹窗 -->
    <a-modal v-model:open="statusModal.visible" title="更新订单状态" @ok="handleConfirmStatus">
      <a-form :model="statusModal.form" ref="statusFormRef">
        <a-form-item label="订单状态">
          <a-select v-model:value="statusModal.form.status">
            <a-select-option value="0">待接单</a-select-option>
            <a-select-option value="1">已接单</a-select-option>
            <a-select-option value="2">仓储分拣</a-select-option>
            <a-select-option value="3">运输中</a-select-option>
            <a-select-option value="4">配送中</a-select-option>
            <a-select-option value="5">已完成</a-select-option>
            <a-select-option value="6">已取消</a-select-option>
          </a-select>
        </a-form-item>
        <a-form-item label="添加物流轨迹">
          <a-input v-model:value="statusModal.form.track_remark" placeholder="如：XX仓库分拣完成，准备装车" />
        </a-form-item>
      </a-form>
    </a-modal>

    <!-- 物流轨迹弹窗 -->
    <a-modal v-model:open="trackModal.visible" title="物流轨迹" width="800px">
      <a-button type="primary" @click="handleAddTrack" style="margin-bottom: 16px">添加轨迹</a-button>
      <a-table :columns="trackColumns" :data-source="trackModal.dataList" rowKey="id">
        <template #bodyCell="{ column, record }">
          <template v-if="column.key === 'operate_time'">
            {{ record.operate_time }}
          </template>
        </template>
      </a-table>

      <!-- 新增轨迹弹窗 -->
      <a-modal v-model:open="addTrackModal.visible" title="添加物流轨迹" @ok="handleSaveTrack">
        <a-form :model="addTrackModal.form" :rules="addTrackModal.rules" ref="trackFormRef">
          <a-form-item label="物流节点" name="node">
            <a-input v-model:value="addTrackModal.form.node" placeholder="如：XX仓储中心、XX运输站" />
          </a-form-item>
          <a-form-item label="节点状态" name="status">
            <a-input v-model:value="addTrackModal.form.status" placeholder="如：分拣完成、装车出发、配送完成" />
          </a-form-item>
          <a-form-item label="操作人" name="operator">
            <a-input v-model:value="addTrackModal.form.operator" />
          </a-form-item>
          <a-form-item label="备注" name="remark">
            <a-textarea v-model:value="addTrackModal.form.remark" />
          </a-form-item>
        </a-form>
      </a-modal>
    </a-modal>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue';
import { message, FormInstance, TagProps } from 'ant-design-vue';
import { listApi, createApi, updateStatusApi } from '/@/api/logisticsOrder';
import { listApi as productListApi } from '/@/api/product';
import { createApi as createTrackApi, getByOrderApi } from '/@/api/logisticsTrack';

const formRef = ref<FormInstance>();
const statusFormRef = ref<FormInstance>();
const trackFormRef = ref<FormInstance>();

// 订单状态颜色
const getStatusColor = (status: string): TagProps['color'] => {
  const colorMap: Record<string, TagProps['color']> = {
    '0': 'default', '1': 'processing', '2': 'processing',
    '3': 'warning', '4': 'warning', '5': 'success', '6': 'error'
  };
  return colorMap[status] || 'default';
};

// 表格列
const columns = [
  { title: '序号', key: 'index', customRender: ({ index }) => index + 1 },
  { title: '订单编号', dataIndex: 'order_no', key: 'order_no' },
  { title: '农产品名称', dataIndex: 'product_name', key: 'product_name' },
  { title: '收件人', dataIndex: 'receiver_name', key: 'receiver_name' },
  { title: '收件电话', dataIndex: 'receiver_phone', key: 'receiver_phone' },
  { title: '收件地址', dataIndex: 'receiver_addr', key: 'receiver_addr' },
  { title: '发货数量', dataIndex: 'quantity', key: 'quantity' },
  { title: '订单总价(元)', dataIndex: 'total_price', key: 'total_price' },
  { title: '订单状态', key: 'status' },
  { title: '创建时间', dataIndex: 'create_time', key: 'create_time' },
  { title: '操作', key: 'action' },
];

// 轨迹表格列
const trackColumns = [
  { title: '序号', key: 'index', customRender: ({ index }) => index + 1 },
  { title: '物流节点', dataIndex: 'node', key: 'node' },
  { title: '节点状态', dataIndex: 'status', key: 'status' },
  { title: '操作人', dataIndex: 'operator', key: 'operator' },
  { title: '操作时间', dataIndex: 'operate_time', key: 'operate_time' },
  { title: '备注', dataIndex: 'remark', key: 'remark' },
];

// 页面数据
const data = reactive({
  loading: false,
  status: '',
  keyword: '',
  dataList: [],
});

// 农产品列表（下拉选择）
const productList = ref<any[]>([]);

// 新增订单弹窗
const modal = reactive({
  visible: false,
  title: '新增物流订单',
  form: {
    product: '',
    user: '',
    receiver_name: '',
    receiver_phone: '',
    receiver_addr: '',
    quantity: 1,
  },
  rules: {
    product: [{ required: true, message: '请选择农产品' }],
    user: [{ required: true, message: '请输入用户ID' }],
    receiver_name: [{ required: true, message: '请输入收件人' }],
    receiver_phone: [{ required: true, message: '请输入收件人电话' }],
    receiver_addr: [{ required: true, message: '请输入收件地址' }],
    quantity: [{ required: true, message: '请输入发货数量' }],
  },
});

// 更新状态弹窗
const statusModal = reactive({
  visible: false,
  form: {
    id: '',
    status: '',
    track_remark: '',
  },
});

// 轨迹弹窗
const trackModal = reactive({
  visible: false,
  orderId: '',
  dataList: [],
});

// 新增轨迹弹窗
const addTrackModal = reactive({
  visible: false,
  form: {
    order: '',
    node: '',
    status: '',
    operator: '',
    remark: '',
  },
  rules: {
    node: [{ required: true, message: '请输入物流节点' }],
    status: [{ required: true, message: '请输入节点状态' }],
    operator: [{ required: true, message: '请输入操作人' }],
  },
});

// 加载订单列表
const getOrderList = async () => {
  data.loading = true;
  try {
    const res = await listApi({ status: data.status, keyword: data.keyword });
    if (res.code === 0) {
      data.dataList = res.data;
    }
  } catch (err) {
    message.error('查询失败');
  } finally {
    data.loading = false;
  }
};

// 加载农产品列表
const getProductList = async () => {
  try {
    const res = await productListApi({});
    if (res.code === 0) {
      productList.value = res.data;
    }
  } catch (err) {
    message.error('加载农产品列表失败');
  }
};

// 新增订单
const handleAdd = () => {
  modal.visible = true;
  modal.form = {
    product: '',
    user: '',
    receiver_name: '',
    receiver_phone: '',
    receiver_addr: '',
    quantity: 1,
  };
};

// 保存订单
const handleSaveOrder = async () => {
  if (!formRef.value) return;
  try {
    await formRef.value.validate();
    const res = await createApi(modal.form);
    if (res.code === 0) {
      message.success('订单创建成功');
      modal.visible = false;
      getOrderList();
    } else {
      message.error(res.msg);
    }
  } catch (err) {
    message.error('表单验证失败');
  }
};

// 更新订单状态
const handleUpdateStatus = (record: any) => {
  statusModal.visible = true;
  statusModal.form = {
    id: record.id,
    status: record.status,
    track_remark: '',
  };
};

// 确认更新状态
const handleConfirmStatus = async () => {
  try {
    const res = await updateStatusApi({ id: statusModal.form.id }, { status: statusModal.form.status });
    if (res.code === 0) {
      message.success('状态更新成功');
      statusModal.visible = false;
      getOrderList();
      // 若填写了轨迹备注，自动添加轨迹
      if (statusModal.form.track_remark) {
        await createTrackApi({
          order: statusModal.form.id,
          node: '',
          status: statusModal.form.track_remark,
          operator: '管理员',
          remark: '',
        });
      }
    } else {
      message.error(res.msg);
    }
  } catch (err) {
    message.error('更新失败');
  }
};

// 查看物流轨迹
const handleViewTrack = async (record: any) => {
  trackModal.visible = true;
  trackModal.orderId = record.id;
  try {
    const res = await getByOrderApi({ order_id: record.id });
    if (res.code === 0) {
      trackModal.dataList = res.data;
    }
  } catch (err) {
    message.error('加载轨迹失败');
  }
};

// 添加轨迹
const handleAddTrack = () => {
  addTrackModal.visible = true;
  addTrackModal.form = {
    order: trackModal.orderId,
    node: '',
    status: '',
    operator: '',
    remark: '',
  };
};

// 保存轨迹
const handleSaveTrack = async () => {
  if (!trackFormRef.value) return;
  try {
    await trackFormRef.value.validate();
    const res = await createTrackApi(addTrackModal.form);
    if (res.code === 0) {
      message.success('轨迹添加成功');
      addTrackModal.visible = false;
      handleViewTrack({ id: trackModal.orderId }); // 刷新轨迹
    } else {
      message.error(res.msg);
    }
  } catch (err) {
    message.error('表单验证失败');
  }
};

onMounted(() => {
  getOrderList();
  getProductList();
});
</script>

<style scoped>
.page-view {
  padding: 24px;
  background: #fff;
  min-height: calc(100vh - 64px);
}
</style>