import { useEffect, useState } from 'react';
import { NavLink, useLocation } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import ThemeToggle from './ThemeToggle';
import { IconDashboard, IconLanding, IconLogout, IconMenu, IconPost, IconPreview, IconX, IconBlog } from '../ui/Icons';

const nav = [
  { to: '/', label: 'Dashboard', icon: IconDashboard, end: true },
  { to: '/inicio', label: 'Inicio', icon: IconLanding },
  { to: '/posts', label: 'Publicaciones', icon: IconPost },
  { to: '/preview', label: 'Vista previa', icon: IconPreview },
  { to: '/configuracion', label: 'Configuración', icon: IconBlog },
];

const titles: Record<string, string> = { '/': 'Dashboard', '/inicio': 'Inicio del sitio', '/posts': 'Publicaciones', '/preview': 'Vista previa', '/configuracion': 'Configuración' };

export default function AppShell({ children }: { children: React.ReactNode }) {
  const { logout } = useAuth();
  const [open, setOpen] = useState(false);
  const loc = useLocation();
  const title = titles[loc.pathname] || 'Admin';
  useEffect(() => { setOpen(false); }, [loc.pathname]);
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') setOpen(false); };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);
  return (
    <div className="app-shell">
      <div className={`overlay ${open ? 'show' : ''}`} onClick={() => setOpen(false)} />
      <aside className={`sidebar ${open ? 'open' : ''}`} aria-label="Navegación principal">
        <div className="brand">
          <div className="brand-mark">JD</div>
          <div><div className="brand-title">Josue Dev</div><div className="brand-sub">Panel de administración</div></div>
        </div>
        <nav className="nav">
          {nav.map(({ to, label, icon: Icon, end }) => (
            <NavLink key={to} to={to} end={end} onClick={() => setOpen(false)}>
              <Icon /> <span>{label}</span>
            </NavLink>
          ))}
        </nav>
        <div className="sidebar-foot">
          <button className="btn ghost" onClick={logout}><IconLogout /> Cerrar sesión</button>
        </div>
      </aside>
      <div className="main-wrap">
        <header className="topbar">
          <div className="topbar-left">
            <button className="btn ghost icon mobile-menu" onClick={() => setOpen(v => !v)} aria-label={open ? 'Cerrar menú' : 'Abrir menú'} aria-expanded={open} aria-controls="sidebar-nav">
              {open ? <IconX /> : <IconMenu />}
            </button>
            <div>
              <h1>{title}</h1>
              <div className="topbar-sub">CMS single-site · contenido real de la web pública</div>
            </div>
          </div>
          <div className="topbar-actions"><ThemeToggle /></div>
        </header>
        <main className="content" id="sidebar-nav">{children}</main>
      </div>
    </div>
  );
}
