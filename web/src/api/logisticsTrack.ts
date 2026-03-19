import { get, post } from '/@/utils/http/axios';

enum URL {
  create = '/myapp/logistics/track/create',
  getByOrder = '/myapp/logistics/track/get_by_order',
}

const createApi = async (data: any) =>
  post<any>({ url: URL.create, params: {}, data: data, headers: {} });
const getByOrderApi = async (params: any) =>
  get<any>({ url: URL.getByOrder, params: params, data: {}, headers: {} });

export { createApi, getByOrderApi };