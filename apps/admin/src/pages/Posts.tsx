import { useEffect, useMemo, useRef, useState } from 'react';
import { Post, cms } from '../api/client';
import { DEFAULT_BLOG_ID, PUBLIC_SITE_URL } from '../api/config';
import { renderMarkdown, stripMarkdown } from '../lib/markdown';
import Toast, { ToastMsg } from '../components/ui/Toast';
import { IconPlus, IconSearch } from '../components/ui/Icons';

const parseTags = (v: string) => v.split(',').map(t => t.trim().toLowerCase()).filter(Boolean).filter((t, i, a) => a.indexOf(t) === i);
const empty = { title: '', slug: '', content: '', tags: '' };
const slugify = (s: string) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'');

export default function Posts() {
  const [posts, setPosts] = useState<Post[]>([]);
  const [form, setForm] = useState(empty);
  const [edit, setEdit] = useState<Post | null>(null);
  const [toast, setToast] = useState<ToastMsg>(null);
  const [loading, setLoading] = useState(false);
  const [q, setQ] = useState('');
  const [status, setStatus] = useState<'ALL' | 'LISTO' | 'BORRADOR'>('ALL');
  const [tab, setTab] = useState<'editor' | 'preview'>('editor');
  const contentRef = useRef<HTMLTextAreaElement>(null);

  const load = async () => { try { const r = await cms.listPosts(DEFAULT_BLOG_ID, undefined, 200, 0); setPosts(r.items); } catch (e: any) { setToast({ type: 'error', text: e.message }); } };
  useEffect(() => { load(); }, []);

  const filtered = useMemo(() => posts.filter(p => {
    if (status !== 'ALL' && p.status !== status) return false;
    if (!q) return true;
    const s = q.toLowerCase();
    return p.title.toLowerCase().includes(s) || p.slug.toLowerCase().includes(s) || (p.tags || []).some(t => t.includes(s));
  }), [posts, q, status]);

  const wrap = (before: string, after = '', placeholder = '') => {
    const el = contentRef.current; if (!el) return;
    const start = el.selectionStart, end = el.selectionEnd;
    const sel = form.content.slice(start, end) || placeholder;
    const next = form.content.slice(0, start) + before + sel + after + form.content.slice(end);
    setForm(f => ({ ...f, content: next }));
    requestAnimationFrame(() => { el.focus(); const pos = start + before.length + sel.length + after.length; el.setSelectionRange(pos, pos); });
  };

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const payload = { title: form.title, slug: form.slug, content: form.content, tags: parseTags(form.tags) };
      if (edit) { await cms.updatePost(edit.post_id, payload); setToast({ type: 'success', text: 'Post actualizado' }); }
      else { await cms.createPost(DEFAULT_BLOG_ID, payload); setToast({ type: 'success', text: 'Post creado en borrador' }); }
      setEdit(null); setForm(empty); await load();
    } catch (e: any) { setToast({ type: 'error', text: e.message }); } finally { setLoading(false); }
  };

  const action = async (fn: () => Promise<any>, ok: string) => {
    try { await fn(); setToast({ type: 'success', text: ok }); load(); } catch (e: any) { setToast({ type: 'error', text: e.message }); }
  };

  const startNew = () => { setEdit(null); setForm(empty); setTab('editor'); };
  const previewHtml = useMemo(() => renderMarkdown(form.content), [form.content]);

  return (
    <div className="page">
      <Toast msg={toast} onClose={() => setToast(null)} />
      <div className="page-header">
        <div><h2>Publicaciones</h2><p>Crea y edita posts en Markdown. Guarda como borrador o publica para que aparezcan en la web.</p></div>
        <button className="btn" onClick={startNew}><IconPlus /> Nuevo post</button>
      </div>

      <div className="editor-shell">
        <div className="card editor-pane">
          <div className="card-header"><div><h3>{edit ? `Editar post #${edit.post_id}` : 'Nuevo post'}</h3><p>{edit ? 'Editando contenido Markdown.' : 'Se crea en borrador.'}</p></div>{edit && <span className="badge primary">Editando</span>}</div>
          <form onSubmit={submit}>
            <div className="form-grid">
              <div className="field full"><label>Título</label><input value={form.title} onChange={e => { const title = e.target.value; setForm(f => ({ ...f, title, slug: !edit && !f.slug || (!edit && f.slug===slugify(f.title)) ? slugify(title) : f.slug })); }} required minLength={5} /></div>
              <div className="field"><label>Slug</label><input value={form.slug} onChange={e => setForm({ ...form, slug: e.target.value })} required pattern="^[a-z0-9]+(?:-[a-z0-9]+)*$" /></div>
              <div className="field"><label>Tags (coma)</label><input value={form.tags} onChange={e => setForm({ ...form, tags: e.target.value })} placeholder="react, web" /></div>
            </div>

            <div className="editor-tabs mobile-only">
              <button type="button" className={`tab ${tab==='editor'?'active':''}`} onClick={()=>setTab('editor')}>Editor</button>
              <button type="button" className={`tab ${tab==='preview'?'active':''}`} onClick={()=>setTab('preview')}>Preview</button>
            </div>

            <div className={`editor-area ${tab==='preview'?'mobile-preview':''}`}>
              <div className="field full" style={{ marginBottom: 0 }}>
                <label>Contenido (Markdown)</label>
                <div className="md-toolbar">
                  <button type="button" className="btn ghost sm" onClick={()=>wrap('## ','','Título')}>H2</button>
                  <button type="button" className="btn ghost sm" onClick={()=>wrap('**','**','negrita')}>B</button>
                  <button type="button" className="btn ghost sm" onClick={()=>wrap('*','*','cursiva')}>I</button>
                  <button type="button" className="btn ghost sm" onClick={()=>wrap('[','](https://)','texto')}>Link</button>
                  <button type="button" className="btn ghost sm" onClick={()=>wrap('\n- ','','item')}>Lista</button>
                  <button type="button" className="btn ghost sm" onClick={()=>wrap('\n> ','','cita')}>Cita</button>
                  <button type="button" className="btn ghost sm" onClick={()=>wrap('`','`','code')}>`code`</button>
                  <button type="button" className="btn ghost sm" onClick={()=>wrap('\n```js\n','\n```\n','console.log("hola")')}>Bloque</button>
                </div>
                <textarea ref={contentRef} value={form.content} onChange={e => setForm({ ...form, content: e.target.value })} required rows={14} className="md-input" placeholder="Escribe en Markdown..." />
              </div>
            </div>

            <div className="toolbar" style={{ marginTop: 14 }}>
              <button className="btn" disabled={loading}>{loading ? 'Guardando...' : (edit ? 'Guardar cambios' : 'Crear borrador')}</button>
              {edit && <button type="button" className="btn secondary" onClick={startNew}>Cancelar</button>}
              {edit && edit.status === 'BORRADOR' && <button type="button" className="btn ok-btn" onClick={() => action(() => cms.markReady(edit.post_id), 'Post publicado')}>Publicar</button>}
              {edit && edit.status === 'LISTO' && <button type="button" className="btn secondary" onClick={() => action(() => cms.toDraft(edit.post_id), 'Post movido a borrador')}>Pasar a borrador</button>}
            </div>
          </form>
        </div>

        <div className={`card preview-pane ${tab==='editor'?'mobile-hidden':''}`}>
          <div className="card-header"><div><h3>Preview del post</h3><p>Así se verá el contenido en la web pública (Markdown renderizado).</p></div><span className="badge">Live local</span></div>
          <div className="post-preview">
            {form.title ? <h1 className="preview-title">{form.title}</h1> : <p className="muted">El título aparecerá aquí…</p>}
            {form.tags && <div className="preview-tags">{parseTags(form.tags).map(t => <span key={t} className="pill">#{t}</span>)}</div>}
            <div className="app-prose" dangerouslySetInnerHTML={{ __html: previewHtml || '<p class="muted">El contenido aparecerá aquí…</p>' }} />
          </div>
        </div>
      </div>

      <div className="card">
        <div className="card-header"><div><h3>Publicaciones</h3><p>{filtered.length} de {posts.length} post(s).</p></div></div>
        <div className="toolbar" style={{ marginBottom: 14 }}>
          <div style={{ position: 'relative', flex: 1, minWidth: 180 }}>
            <IconSearch style={{ position: 'absolute', left: 10, top: 11, width: 16, height: 16, color: 'var(--muted)' }} />
            <input value={q} onChange={e => setQ(e.target.value)} placeholder="Buscar..." style={{ paddingLeft: 32 }} />
          </div>
          <select value={status} onChange={e => setStatus(e.target.value as any)} style={{ width: 160 }}>
            <option value="ALL">Todos</option><option value="LISTO">Listos</option><option value="BORRADOR">Borradores</option>
          </select>
        </div>
        <div className="table-wrap">
          <table><thead><tr><th>Post</th><th>Estado</th><th>Acciones</th></tr></thead><tbody>
            {filtered.map(p => (
              <tr key={p.post_id}>
                <td><div style={{ fontWeight: 600 }}>{p.title}</div><div className="muted" style={{ fontSize: '.78rem' }}>/{p.slug}</div><div className="muted" style={{ fontSize: '.78rem' }}>{stripMarkdown(p.content).slice(0,90)}{p.content.length>90?'…':''}</div></td>
                <td><span className={`badge ${p.status === 'LISTO' ? 'ok' : 'warn'}`}>{p.status}</span></td>
                <td><div className="table-actions">
                  <button className="btn sm secondary" onClick={() => { setEdit(p); setForm({ title: p.title, slug: p.slug, content: p.content, tags: (p.tags || []).join(', ') }); setTab('editor'); window.scrollTo({ top: 0, behavior: 'smooth' }); }}>Editar</button>
                  {p.status === 'BORRADOR'
                    ? <button className="btn sm ok-btn" onClick={() => action(() => cms.markReady(p.post_id), 'Post publicado')}>Publicar</button>
                    : <button className="btn sm secondary" onClick={() => action(() => cms.toDraft(p.post_id), 'Movido a borrador')}>Borrador</button>}
                  {p.status === 'LISTO' && <a className="btn sm ghost" href={`${PUBLIC_SITE_URL}/blog/${p.slug}`} target="_blank" rel="noreferrer">Ver</a>}
                  <button className="btn sm danger" onClick={() => { if (confirm('¿Eliminar post?')) action(() => cms.deletePost(p.post_id), 'Post eliminado'); }}>Eliminar</button>
                </div></td>
              </tr>
            ))}
            {filtered.length === 0 && <tr><td colSpan={3}><div className="empty">No hay posts para mostrar</div></td></tr>}
          </tbody></table>
        </div>
      </div>
    </div>
  );
}
