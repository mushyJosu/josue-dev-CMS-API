import { useEffect, useState } from 'react';
import { cms } from '../api/client';
import { DEFAULT_BLOG_ID, PUBLIC_SITE_URL } from '../api/config';
import PreviewPane from '../components/preview/PreviewPane';
import Toast, { ToastMsg } from '../components/ui/Toast';
import { renderMarkdown } from '../lib/markdown';
import { IconExternal } from '../components/ui/Icons';

export default function HomePage() {
  const [headline, setHeadline] = useState('');
  const [summary, setSummary] = useState('');
  const [introMd, setIntroMd] = useState('');
  const [showRecent, setShowRecent] = useState(true);
  const [recentLimit, setRecentLimit] = useState(5);
  const [toast, setToast] = useState<ToastMsg>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [postsReady, setPostsReady] = useState(0);
  const [tab, setTab] = useState<'editor' | 'preview'>('editor');

  useEffect(() => { (async () => {
    try {
      const [l, p] = await Promise.all([cms.getLanding(), cms.listPosts(DEFAULT_BLOG_ID, 'LISTO', 1, 0).catch(() => ({ total: 0, items: [] }))]);
      setHeadline(l.headline || ''); setSummary(l.summary || ''); setIntroMd(l.intro_md || '');
      setShowRecent(l.show_recent_posts ?? true); setRecentLimit(l.recent_posts_limit ?? 5);
      setPostsReady(p.total || 0);
    } catch (e: any) { setToast({ type: 'error', text: e.message }); }
    finally { setLoading(false); }
  })(); }, []);

  const save = async (e: React.FormEvent) => {
    e.preventDefault();
    setSaving(true);
    try {
      await cms.saveLanding({
        headline, summary, intro_md: introMd,
        show_recent_posts: showRecent, recent_posts_limit: Number(recentLimit),
      });
      setToast({ type: 'success', text: 'Inicio guardado. La web pública se actualiza al recargar.' });
    } catch (e: any) { setToast({ type: 'error', text: e.message }); }
    finally { setSaving(false); }
  };

  if (loading) return <div className="page"><div className="card"><div className="skeleton" style={{ height: 240 }} /></div></div>;

  return (
    <div className="page">
      <Toast msg={toast} onClose={() => setToast(null)} />
      <div className="page-header">
        <div><h2>Inicio del sitio</h2><p>Edita la Home pública real. Lo que guardes aquí se refleja en la web pública.</p></div>
        <a className="btn secondary" href={PUBLIC_SITE_URL} target="_blank" rel="noreferrer"><IconExternal /> Abrir sitio público</a>
      </div>

      <div className="editor-tabs mobile-only" style={{marginBottom:0}}>
        <button type="button" className={`tab ${tab==='editor'?'active':''}`} onClick={()=>setTab('editor')}>Editor</button>
        <button type="button" className={`tab ${tab==='preview'?'active':''}`} onClick={()=>setTab('preview')}>Preview live</button>
      </div>

      <div className="editor-shell">
        <div className={`split-pane ${tab==='preview'?'mobile-hidden':''}`} style={{ gap: 20 }}>
          <form onSubmit={save} style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
            <div className="card">
              <div className="card-header"><div><h3>Hero principal</h3><p>Sección superior de la Home pública.</p></div><span className="badge ok">CMS-driven</span></div>
              <div className="field"><label>Headline</label><input value={headline} onChange={e => setHeadline(e.target.value)} required minLength={5} maxLength={120} /></div>
              <div className="field"><label>Summary</label><textarea value={summary} onChange={e => setSummary(e.target.value)} rows={2} maxLength={300} /></div>
              <div className="field"><label>Intro (Markdown)</label><textarea value={introMd} onChange={e => setIntroMd(e.target.value)} rows={5} placeholder="Texto introductorio en Markdown..." /></div>
              <div className="muted" style={{fontSize:'.83rem'}}>Los enlaces subrayados «Ver posts» y «Hablemos» se muestran siempre al final del summary; no son botones ni se editan aquí.</div>
            </div>

            <div className="card">
              <div className="card-header"><div><h3>Publicaciones recientes</h3><p>Bloque automático con posts en estado LISTO.</p></div></div>
              <div className="form-grid">
                <div className="field"><label style={{display:'flex',gap:8,alignItems:'center'}}><input type="checkbox" checked={showRecent} onChange={e=>setShowRecent(e.target.checked)} style={{width:'auto'}} /> Mostrar publicaciones recientes</label></div>
                <div className="field"><label>Límite</label><input type="number" min={1} max={12} value={recentLimit} onChange={e=>setRecentLimit(Number(e.target.value))} /></div>
              </div>
              <div className="muted" style={{fontSize:'.83rem'}}>Actualmente hay {postsReady} post(s) publicado(s) visibles.</div>
            </div>

            <div className="toolbar"><button className="btn" disabled={saving}>{saving ? 'Guardando...' : 'Guardar inicio'}</button><span className="muted" style={{fontSize:'.82rem'}}>Los cambios se ven en la web pública tras guardar.</span></div>
          </form>
        </div>

        <div className={`split-pane preview-pane ${tab==='editor'?'mobile-hidden':''}`}>
          <PreviewPane url={PUBLIC_SITE_URL} title="Home pública (live)" />
          <div className="card card-ghost" style={{marginTop:16}}>
            <div className="card-header"><div><h3>Preview local</h3><p>Render rápido del contenido antes de guardar.</p></div></div>
            <div className="app-prose" style={{fontSize:'.92rem'}}>
              <h2>{headline || 'Headline'}</h2>
              <p>
                {summary}{' '}
                <span style={{textDecoration:'underline', textDecorationStyle:'dashed', textUnderlineOffset:4}}>Ver posts</span>
                {' '}o{' '}
                <span style={{textDecoration:'underline', textDecorationStyle:'dashed', textUnderlineOffset:4}}>Hablemos</span>.
              </p>
              {introMd && <div dangerouslySetInnerHTML={{__html: renderMarkdown(introMd)}} />}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
