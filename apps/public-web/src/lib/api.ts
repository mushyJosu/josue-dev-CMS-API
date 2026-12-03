export const CMS = import.meta.env.PUBLIC_CMS_API_URL || 'http://localhost:8001';
export const METRICS = import.meta.env.PUBLIC_METRICS_API_URL || 'http://localhost:8002';
export const BLOG_ID = Number(import.meta.env.PUBLIC_DEFAULT_BLOG_ID || 1);

export type Section = { title: string; content: string; order: number; enabled?: boolean };
export type Landing = {
  headline: string;
  summary?: string | null;
  intro_md?: string | null;
  cta_primary_label?: string | null;
  cta_primary_url?: string | null;
  cta_secondary_label?: string | null;
  cta_secondary_url?: string | null;
  show_recent_posts?: boolean;
  recent_posts_limit?: number;
  sections: Section[];
  updated_at?: string;
};
export type Post = { post_id:number; blog_id:number; title:string; slug:string; content:string; tags?:string[]; status:string; created_at:string; updated_at:string };

async function get<T>(url:string): Promise<T> {
  const r = await fetch(url, { headers: {'Accept':'application/json'} });
  if(!r.ok) throw new Error(`HTTP ${r.status}`);
  return r.json() as Promise<T>;
}

export async function getLanding(): Promise<Landing | null> {
  try { return await get<Landing>(`${CMS}/api/v1/landing`); } catch { return null; }
}
export async function getPosts(): Promise<Post[]> {
  try { const data = await get<{items:Post[]}>(`${CMS}/api/v1/blogs/${BLOG_ID}/posts?status=LISTO&limit=100&offset=0`); return data.items || []; } catch { return []; }
}
export async function getPostBySlug(slug:string): Promise<Post|null> {
  const posts = await getPosts();
  return posts.find(p => p.slug === slug) || null;
}
export async function getPostsByTag(tag:string): Promise<Post[]> {
  const posts = await getPosts();
  return posts.filter(p => (p.tags||[]).includes(tag));
}
export async function getAllTags(): Promise<string[]> {
  const posts = await getPosts();
  const set = new Set<string>();
  posts.forEach(p => (p.tags||[]).forEach(t => set.add(t)));
  return Array.from(set).sort();
}
