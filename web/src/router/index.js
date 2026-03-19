import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router';
import AdminLogin from '/@/views/admin-login.vue';
import Main from '/@/views/main.vue';
import Product from '/@/views/product.vue';
import LogisticsOrder from '/@/views/logisticsOrder.vue';
import User from '/@/views/user.vue';
import OpLog from '/@/views/op-log.vue';
import { ADMIN_USER_TOKEN, USER_TOKEN } from '/@/store/constants'

// 路由权限白名单
const allowList = ['adminLogin', 'login', 'register', 'portal', 'search', 'detail', '403', '404']
// 前台登录地址
const loginRoutePath = '/index/login'
// 后台登录地址
const adminLoginRoutePath = '/adminLogin'

// 核心：定义所有路由（包含原有+新增的农产品/物流订单）
const routes: RouteRecordRaw[] = [
  { path: '/', redirect: '/admin-login' },
  { path: '/admin-login', name: 'adminLogin', component: AdminLogin },
  {
    path: '/main',
    component: Main,
    children: [
      // 新增农产品管理路由
      { path: '/product', name: 'product', component: Product },
      // 新增物流订单路由
      { path: '/logisticsOrder', name: 'logisticsOrder', component: LogisticsOrder },
      // 保留原有路由
      { path: '/user', name: 'user', component: User },
      { path: '/op-log', name: 'opLog', component: OpLog },
      // 如需保留其他原有路由（如登录日志/错误日志/系统信息），在这里补充：
       { path: '/loginLog', name: 'loginLog', component: () => import('/@/views/login-log.vue') },
      { path: '/errorLog', name: 'errorLog', component: () => import('/@/views/error-log.vue') },
       { path: '/sysInfo', name: 'sysInfo', component: () => import('/@/views/sys-info.vue') },
    ],
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes: routes,
});

// 保留原有路由权限拦截逻辑（完全不变）
router.beforeEach(async (to, from, next) => {
  console.log(to, from)

  /** 路由 **/
  if (to.path.startsWith('/admin')) {
    if (localStorage.getItem(ADMIN_USER_TOKEN)) {
      if (to.path === adminLoginRoutePath) {
        next({ path: '/' })
      } else {
        next()
      }
    } else {
      if (allowList.includes(to.name as string)) {
        // 在免登录名单，直接进入
        next()
      } else {
        next({ path: adminLoginRoutePath, query: { redirect: to.fullPath } })
      }
    }
  } else {
    // 补充：处理非/admin开头的路由（如main/product等）
    if (localStorage.getItem(ADMIN_USER_TOKEN)) {
      // 已登录，正常跳转
      next()
    } else {
      // 未登录，跳后台登录页
      next({ path: adminLoginRoutePath, query: { redirect: to.fullPath } })
    }
  }
});

router.afterEach((_to) => {
  // 回到顶部
  let html = document.getElementById("html");
  if(html){
    html.scrollTo(0, 0)
  }
});

export default router;