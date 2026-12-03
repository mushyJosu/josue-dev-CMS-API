import { useEffect, useMemo, useState } from 'react';
import { IconExternal, IconRefresh } from '../ui/Icons';

type Mode = 'desktop' | 'tablet' | 'mobile';
export default function PreviewPane({ url, title = 'Preview' }: { url: string; title?: string }) {
  const [mode, setMode] = useState<Mode>('desktop');
  const [key, setKey] = useState(0);
  const [loaded, setLoaded] = useState(false);
  const src = useMemo(() => {
    try { const u = new URL(url); u.searchParams.set('embed', '1'); return u.toString(); }
    catch { return url; }
  }, [url]);
  useEffect(() => { setLoaded(false); }, [src, key]);
  return (
    <div className="preview-shell">
      <div className="preview-bar">
        <strong style={{ fontSize: '.85rem' }}>{title}</strong>
        <div className="url" title={src}>{src}</div>
        <select value={mode} onChange={e => setMode(e.target.value as Mode)} style={{ width: 130 }} aria-label="Modo de dispositivo">
          <option value="desktop">Desktop</option>
          <option value="tablet">Tablet</option>
          <option value="mobile">Móvil</option>
        </select>
        <button className="btn ghost sm icon" onClick={() => { setKey(k => k + 1); }} title="Recargar"><IconRefresh /></button>
        <a className="btn ghost sm icon" href={src} target="_blank" rel="noreferrer" title="Abrir"><IconExternal /></a>
      </div>
      <div className={`preview-frame-wrap ${mode !== 'desktop' ? mode : ''}`}>
        {!loaded && <div className="preview-loading">Cargando preview…</div>}
        <iframe key={key} src={src} title={title} loading="lazy" onLoad={() => setLoaded(true)} />
      </div>
    </div>
  );
}
