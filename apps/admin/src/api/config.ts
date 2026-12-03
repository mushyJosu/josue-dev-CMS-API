export const CMS_API = import.meta.env.VITE_CMS_API_URL || 'http://localhost:8001';
export const METRICS_API = import.meta.env.VITE_METRICS_API_URL || 'http://localhost:8002';
export const BUILDER_API = import.meta.env.VITE_BUILDER_API_URL || 'http://localhost:8003';
export const PUBLIC_SITE_URL = import.meta.env.VITE_PUBLIC_SITE_URL || 'http://localhost:4321';
export const DEFAULT_BLOG_ID = Number(import.meta.env.VITE_DEFAULT_BLOG_ID || 1);

export const tokens = {
  get cms() { return sessionStorage.getItem('token_cms'); },
  get metrics() { return sessionStorage.getItem('token_metrics'); },
  get builder() { return sessionStorage.getItem('token_builder'); },
  set(cms:string, metrics?:string, builder?:string) {
    sessionStorage.setItem('token_cms', cms);
    if (metrics) sessionStorage.setItem('token_metrics', metrics);
    if (builder) sessionStorage.setItem('token_builder', builder);
  },
  clear() { sessionStorage.removeItem('token_cms'); sessionStorage.removeItem('token_metrics'); sessionStorage.removeItem('token_builder'); }
};
export function getToken(){ return tokens.cms; }
export function setToken(t:string){ sessionStorage.setItem('token_cms', t); }
export function clearToken(){ tokens.clear(); }
