import { get, post } from '/@/utils/http/axios';

enum URL {
  list = '/myapp/product/list',
  save = '/myapp/product/save',
  delete = '/myapp/product/delete',
}

const listApi = async (params: any) =>
  get<any>({ url: URL.list, params: params, data: {}, headers: {} });
const saveApi = async (data: any) =>
  post<any>({ url: URL.save, params: {}, data: data, headers: {} });
const deleteApi = async (params: any) =>
  post<any>({ url: URL.delete, params: params, headers: {} });

export { listApi, saveApi, deleteApi };