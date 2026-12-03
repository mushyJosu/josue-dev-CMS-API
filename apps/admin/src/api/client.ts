import { CMS_API, METRICS_API, tokens } from './config';

export type Blog = { blog_id:number; name:string; description?:string|null; created_at:string };
export type Post = { post_id:number; blog_id:number; title:string; slug:string; content:string; tags?:string[]; status:'BORRADOR'|'LISTO'; created_at:string; updated_at:string };
export type PostList = { items:Post[]; total:number };
export type Landing = {
  headline:string; summary?:string|null; intro_md?:string|null;
  show_recent_posts?:boolean; recent_posts_limit?:number;
  updated_at:string;
};

async function request(base:string, path:string, opts:RequestInit = {}, token?:string|null, auth=true) {
  const headers: Record<string,string> = { 'Content-Type':'application/json', ...(opts.headers as any||{}) };
  if (auth && token) headers['Authorization'] = `Bearer ${token}`;
  const res = await fetch(`${base}${path}`, { ...opts, headers });
  if (res.status === 401 && auth) { tokens.clear(); throw new Error('No autenticado o sesión expirada'); }
  if (res.status === 204) return null;
  const text = await res.text();
  let data:any = null; try { data = text ? JSON.parse(text) : null; } catch { data = text; }
  if (!res.ok) throw new Error((data && (data.detail || data.message)) || `Error ${res.status}`);
  return data;
}

export const auth = {
  login: (username:string,password:string) => request(CMS_API,'/api/v1/auth/login',{method:'POST',body:JSON.stringify({username,password})},null,false),
  loginMetrics: (username:string,password:string) => request(METRICS_API,'/api/v1/auth/login',{method:'POST',body:JSON.stringify({username,password})},null,false),
};

export const cms = {
  listBlogs: ():Promise<Blog[]> => request(CMS_API,'/api/v1/blogs',{},tokens.cms),
  getBlog: (id:number):Promise<Blog> => request(CMS_API,`/api/v1/blogs/${id}`,{},null,false),
  updateBlog: (id:number,b:{name:string;description?:string}) => request(CMS_API,`/api/v1/blogs/${id}`,{method:'PUT',body:JSON.stringify(b)},tokens.cms),
  listPosts: (blogId:number,status?:string,limit=50,offset=0):Promise<PostList> => request(CMS_API,`/api/v1/blogs/${blogId}/posts?limit=${limit}&offset=${offset}${status?`&status=${status}`:''}`,{},null,false),
  getPost: (id:number):Promise<Post> => request(CMS_API,`/api/v1/posts/${id}`,{},null,false),
  createPost: (blogId:number,p:{title:string;slug:string;content:string;tags:string[]}) => request(CMS_API,`/api/v1/blogs/${blogId}/posts`,{method:'POST',body:JSON.stringify(p)},tokens.cms),
  updatePost: (id:number,p:{title:string;slug:string;content:string;tags:string[]}) => request(CMS_API,`/api/v1/posts/${id}`,{method:'PUT',body:JSON.stringify(p)},tokens.cms),
  deletePost: (id:number) => request(CMS_API,`/api/v1/posts/${id}`,{method:'DELETE'},tokens.cms),
  markReady: (id:number) => request(CMS_API,`/api/v1/posts/${id}/mark-ready`,{method:'POST'},tokens.cms),
  toDraft: (id:number) => request(CMS_API,`/api/v1/posts/${id}/back-to-draft`,{method:'POST'},tokens.cms),
  getLanding: ():Promise<Landing> => request(CMS_API,'/api/v1/landing',{},null,false),
  saveLanding: (l:Partial<Landing>) => request(CMS_API,'/api/v1/landing',{method:'PUT',body:JSON.stringify(l)},tokens.cms),
};

export async function queryMetrics(blogId:number, desde?:string, hasta?:string) {
  const t = tokens.metrics;
  const query = `query($blogId:Int!,$desde:Date,$hasta:Date){ metricas(blogId:$blogId,desde:$desde,hasta:$hasta){ blogId visitas visitantesUnicos } }`;
  const variables:any = { blogId };
  if (desde) variables.desde = desde; if (hasta) variables.hasta = hasta;
  const res = await fetch(`${METRICS_API}/graphql`, { method:'POST', headers:{ 'Content-Type':'application/json', ...(t?{Authorization:`Bearer ${t}`}:{}) }, body: JSON.stringify({query, variables}) });
  if (res.status === 401) { tokens.clear(); throw new Error('No autenticado'); }
  const data = await res.json();
  if (data.errors) throw new Error(data.errors[0]?.message || 'Error GraphQL');
  return data.data.metricas as {blogId:number; visitas:number; visitantesUnicos:number};
}
