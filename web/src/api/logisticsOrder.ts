import { get, post } from '/@/utils/http/axios';

enum URL {
  list = '/myapp/logistics/order/list',
  create = '/myapp/logistics/order/create',
  updateStatus = '/myapp/logistics/order/update_status',
}

const listApi = async (params: any) =>
  get<any>({ url: URL.list, params: params, data: {}, headers: {} });
const createApi = async (data: any) =>
  post<any>({ url: URL.create, params: {}, data: data, headers: {} });
const updateStatusApi = async (params: any, data: any) =>
  post<any>({ url: URL.updateStatus, params: params, data: data, headers: {} });

export { listApi, createApi, updateStatusApi };