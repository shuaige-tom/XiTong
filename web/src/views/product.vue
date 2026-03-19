<template>
  <div class="page-view">
    <a-button type="primary" @click="handleAdd" style="margin-bottom: 16px">新增农产品</a-button>
    <a-input placeholder="请输入农产品名称搜索" v-model:value="data.keyword" style="margin-bottom: 16px" />
    <a-table
      :loading="data.loading"
      :columns="columns"
      :data-source="data.dataList"
      rowKey="id"
    >
      <template #bodyCell="{ column, record }">
        <template v-if="column.key === 'action'">
          <a-button type="link" @click="handleEdit(record)">编辑</a-button>
          <a-button type="link" danger @click="handleDelete(record)">删除</a-button>
        </template>
      </template>
    </a-table>

    <!-- 新增/编辑弹窗 -->
    <a-modal
      v-model:open="modal.visible"
      :title="modal.title"
      @ok="handleOk"
    >
      <a-form :model="modal.form" :rules="modal.rules" ref="formRef">
        <a-form-item label="农产品名称" name="product_name">
          <a-input v-model:value="modal.form.product_name" />
        </a-form-item>
        <a-form-item label="品类" name="category">
          <a-select v-model:value="modal.form.category">
            <a-select-option value="0">果蔬类</a-select-option>
            <a-select-option value="1">粮油类</a-select-option>
            <a-select-option value="2">禽蛋类</a-select-option>
            <a-select-option value="3">水产类</a-select-option>
            <a-select-option value="4">生鲜肉类</a-select-option>
            <a-select-option value="5">其他</a-select-option>
          </a-select>
        </a-form-item>
        <a-form-item label="产地" name="origin">
          <a-input v-model:value="modal.form.origin" />
        </a-form-item>
        <a-form-item label="保鲜期(天)" name="fresh_period">
          <a-input-number v-model:value="modal.form.fresh_period" />
        </a-form-item>
        <a-form-item label="库存数量" name="stock">
          <a-input-number v-model:value="modal.form.stock" />
        </a-form-item>
        <a-form-item label="单价(元)" name="price">
          <a-input-number v-model:value="modal.form.price" precision="2" />
        </a-form-item>
        <a-form-item label="仓储地址" name="storage_addr">
          <a-input v-model:value="modal.form.storage_addr" />
        </a-form-item>
        <a-form-item label="状态" name="status">
          <a-select v-model:value="modal.form.status">
            <a-select-option value="0">上架</a-select-option>
            <a-select-option value="1">下架</a-select-option>
          </a-select>
        </a-form-item>
      </a-form>
    </a-modal>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue';
import { message, FormInstance } from 'ant-design-vue';
import { listApi, saveApi, deleteApi } from '/@/api/product';

const formRef = ref<FormInstance>();
// 表格列
const columns = [
  { title: '序号', key: 'index', customRender: ({ index }) => index + 1 },
  { title: '农产品名称', dataIndex: 'product_name', key: 'product_name' },
  { title: '品类', dataIndex: 'category_text', key: 'category_text' },
  { title: '产地', dataIndex: 'origin', key: 'origin' },
  { title: '保鲜期(天)', dataIndex: 'fresh_period', key: 'fresh_period' },
  { title: '库存', dataIndex: 'stock', key: 'stock' },
  { title: '单价(元)', dataIndex: 'price', key: 'price' },
  { title: '仓储地址', dataIndex: 'storage_addr', key: 'storage_addr' },
  { title: '状态', dataIndex: 'status_text', key: 'status_text' },
  { title: '操作', key: 'action' },
];

// 页面数据
const data = reactive({
  loading: false,
  keyword: '',
  dataList: [],
});

// 弹窗数据
const modal = reactive({
  visible: false,
  title: '',
  editFlag: false,
  form: {
    id: undefined,
    product_name: '',
    category: '',
    origin: '',
    fresh_period: 0,
    stock: 0,
    price: 0,
    storage_addr: '',
    status: '0',
  },
  rules: {
    product_name: [{ required: true, message: '请输入农产品名称' }],
    category: [{ required: true, message: '请选择品类' }],
    origin: [{ required: true, message: '请输入产地' }],
    fresh_period: [{ required: true, message: '请输入保鲜期' }],
    stock: [{ required: true, message: '请输入库存数量' }],
    price: [{ required: true, message: '请输入单价' }],
    storage_addr: [{ required: true, message: '请输入仓储地址' }],
  },
});

// 加载列表
const getList = async () => {
  data.loading = true;
  try {
    const res = await listApi({ keyword: data.keyword });
    if (res.code === 0) {
      data.dataList = res.data;
    }
  } catch (err) {
    message.error('查询失败');
  } finally {
    data.loading = false;
  }
};

// 新增
const handleAdd = () => {
  modal.visible = true;
  modal.title = '新增农产品';
  modal.editFlag = false;
  modal.form = {
    id: undefined,
    product_name: '',
    category: '',
    origin: '',
    fresh_period: 0,
    stock: 0,
    price: 0,
    storage_addr: '',
    status: '0',
  };
};

// 编辑
const handleEdit = (record: any) => {
  modal.visible = true;
  modal.title = '编辑农产品';
  modal.editFlag = true;
  modal.form = { ...record };
};

// 保存
const handleOk = async () => {
  if (!formRef.value) return;
  try {
    await formRef.value.validate();
    const res = await saveApi(modal.form);
    if (res.code === 0) {
      message.success(modal.editFlag ? '编辑成功' : '新增成功');
      modal.visible = false;
      getList();
    } else {
      message.error(res.msg);
    }
  } catch (err) {
    message.error('表单验证失败');
  }
};

// 删除
const handleDelete = async (record: any) => {
  try {
    const res = await deleteApi({ id: record.id });
    if (res.code === 0) {
      message.success('删除成功');
      getList();
    } else {
      message.error(res.msg);
    }
  } catch (err) {
    message.error('删除失败');
  }
};

onMounted(() => {
  getList();
});
</script>

<style scoped>
.page-view {
  padding: 24px;
  background: #fff;
  min-height: calc(100vh - 64px);
}
</style>