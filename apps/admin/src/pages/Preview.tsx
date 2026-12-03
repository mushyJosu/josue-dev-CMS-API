import { useMemo, useState } from 'react';
import { PUBLIC_SITE_URL } from '../api/config';
import PreviewPane from '../components/preview/PreviewPane';

const routes = ['/', '/blog', '/portafolio', '/contacto'];
export default function Preview() {
  const [path, setPath] = useState('/');
  const [custom, setCustom] = useState('');
  const url = useMemo(() => {
    const b = PUBLIC_SITE_URL.replace(/\/$/, '');
    const p = (custom.trim() || path).startsWith('/') ? (custom.trim() || path) : `/${custom.trim() || path}`;
    return `${b}${p}`;
  }, [path, custom]);
  return (
    <div className="page">
      <div className="page-header"><div><h2>Vista previa en vivo</h2><p>Muestra el sitio público real. Los cambios se reflejan después de guardar/publicar en el CMS.</p></div></div>
      <div className="card">
        <div className="form-grid">
          <div className="field"><label>Ruta rápida</label><select value={path} onChange={e => { setPath(e.target.value); setCustom(''); }}>{routes.map(r => <option key={r} value={r}>{r}</option>)}</select></div>
          <div className="field"><label>Ruta personalizada</label><input value={custom} onChange={e => setCustom(e.target.value)} placeholder="/blog/mi-post" /></div>
        </div>
        <div className="muted" style={{ fontSize: '.83rem' }}>Preview live del sitio público ({PUBLIC_SITE_URL}). Para contenido nuevo, guarda primero.</div>
      </div>
      <div className="preview-page-wrap"><PreviewPane url={url} title="Sitio público" /></div>
    </div>
  );
}
