import { useEffect, useMemo, useState } from 'react';
import { cms, queryMetrics } from '../api/client';
import { DEFAULT_BLOG_ID } from '../api/config';
import StatCard from '../components/charts/StatCard';
import BarCompareChart from '../components/charts/BarCompareChart';
import DonutChart from '../components/charts/DonutChart';

export default function Dashboard() {
  const [metrics, setMetrics] = useState<{ visitas: number; visitantesUnicos: number } | null>(null);
  const [blogName, setBlogName] = useState('');
  const [posts, setPosts] = useState<{ total: number; ready: number; draft: number }>({ total: 0, ready: 0, draft: 0 });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => { (async () => {
    try {
      const [b, all, ready, draft, m] = await Promise.all([
        cms.getBlog(DEFAULT_BLOG_ID).catch(() => null),
        cms.listPosts(DEFAULT_BLOG_ID, undefined, 1, 0).catch(() => ({ total: 0, items: [] })),
        cms.listPosts(DEFAULT_BLOG_ID, 'LISTO', 1, 0).catch(() => ({ total: 0, items: [] })),
        cms.listPosts(DEFAULT_BLOG_ID, 'BORRADOR', 1, 0).catch(() => ({ total: 0, items: [] })),
        queryMetrics(DEFAULT_BLOG_ID).catch(() => null),
      ]);
      if (b) setBlogName(b.name);
      setPosts({ total: all.total || 0, ready: ready.total || 0, draft: draft.total || 0 });
      if (m) setMetrics({ visitas: m.visitas, visitantesUnicos: m.visitantesUnicos });
    } catch (e: any) { setError(e.message); }
    finally { setLoading(false); }
  })(); }, []);

  const engagement = useMemo(() => {
    if (!metrics || metrics.visitas <= 0) return 0;
    return Math.round((metrics.visitantesUnicos / metrics.visitas) * 100);
  }, [metrics]);

  if (loading) return <div className="page"><div className="grid grid-4">{[1,2,3,4].map(i => <div key={i} className="card"><div className="skeleton" style={{height:90}} /></div>)}</div><div className="grid grid-2"><div className="card"><div className="skeleton" style={{height:220}} /></div><div className="card"><div className="skeleton" style={{height:220}} /></div></div></div>;

  return (
    <div className="page">
      <div className="page-header">
        <div><h2>Resumen general</h2><p>Blog por defecto: #{DEFAULT_BLOG_ID}{blogName ? ` · ${blogName}` : ''}. Métricas agregadas desde metrics-api (GraphQL).</p></div>
        <span className="pill">Datos reales actuales</span>
      </div>
      {error && <div className="error">{error}</div>}

      <div className="grid grid-4">
        <StatCard label="Visitas totales" value={metrics?.visitas ?? '—'} meta="Acumulado registrado" />
        <StatCard label="Visitantes únicos" value={metrics?.visitantesUnicos ?? '—'} meta="Por visitor_id" />
        <StatCard label="Posts totales" value={posts.total} meta={`${posts.ready} listos / ${posts.draft} borradores`} />
        <StatCard label="Tasa únicos/visitas" value={`${engagement}%`} meta="Relación sobre agregados" />
      </div>

      <div className="grid grid-2">
        <div className="card">
          <div className="card-header"><div><h3>Audiencia</h3><p>Comparativa de métricas disponibles</p></div></div>
          <BarCompareChart items={[
            { label: 'Visitas', value: metrics?.visitas || 0, color: 'var(--chart-a)' },
            { label: 'Visitantes únicos', value: metrics?.visitantesUnicos || 0, color: 'var(--chart-b)' },
            { label: 'Posts publicados', value: posts.ready, color: 'var(--chart-c)' },
          ]} />
        </div>
        <div className="card">
          <div className="card-header"><div><h3>Estado de contenido</h3><p>Distribución de posts por estado</p></div></div>
          <DonutChart
            centerValue={posts.total}
            centerLabel="Posts"
            items={[
              { label: 'Listos', value: posts.ready, color: 'var(--ok)' },
              { label: 'Borradores', value: posts.draft, color: 'var(--warn)' },
            ]}
          />
        </div>
      </div>

      <div className="card card-ghost">
        <div className="card-header"><div><h3>Nota de métricas</h3><p>La API actual expone agregados (visitas y visitantes únicos). Las gráficas muestran comparativas y composición con datos reales; no se inventan series temporales.</p></div></div>
      </div>
    </div>
  );
}
