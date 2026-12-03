import { useEffect, useState } from 'react';
import { cms } from '../api/client';
import { DEFAULT_BLOG_ID } from '../api/config';
import Toast, { ToastMsg } from '../components/ui/Toast';

export default function Settings() {
  const [name, setName] = useState('');
  const [description, setDescription] = useState('');
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [toast, setToast] = useState<ToastMsg>(null);

  useEffect(() => { (async () => {
    try { const b = await cms.getBlog(DEFAULT_BLOG_ID); setName(b.name); setDescription(b.description || ''); }
    catch (e: any) { setToast({ type: 'error', text: e.message }); }
    finally { setLoading(false); }
  })(); }, []);

  const save = async (e: React.FormEvent) => {
    e.preventDefault(); setSaving(true);
    try { await cms.updateBlog(DEFAULT_BLOG_ID, { name, description }); setToast({ type: 'success', text: 'Configuración guardada' }); }
    catch (e: any) { setToast({ type: 'error', text: e.message }); }
    finally { setSaving(false); }
  };

  if (loading) return <div className="page"><div className="card"><div className="skeleton" style={{height:160}}/></div></div>;
  return (
    <div className="page">
      <Toast msg={toast} onClose={() => setToast(null)} />
      <div className="page-header"><div><h2>Configuración del sitio</h2><p>Single-site: este sitio es la fuente de la web pública. La gestión multi-blog se mantiene fuera del flujo principal.</p></div></div>
      <div className="card" style={{ maxWidth: 760 }}>
        <div className="card-header"><div><h3>Identidad del sitio</h3><p>Usada internamente por el CMS (blog por defecto #{DEFAULT_BLOG_ID}).</p></div></div>
        <form onSubmit={save}>
          <div className="field"><label>Nombre del sitio</label><input value={name} onChange={e => setName(e.target.value)} required minLength={3} /></div>
          <div className="field"><label>Descripción</label><textarea value={description} onChange={e => setDescription(e.target.value)} rows={3} /></div>
          <button className="btn" disabled={saving}>{saving ? 'Guardando...' : 'Guardar configuración'}</button>
        </form>
      </div>
    </div>
  );
}
