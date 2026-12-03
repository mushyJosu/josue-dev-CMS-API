import { useEffect, useState } from 'react';
import { IconMoon, IconSun } from '../ui/Icons';

export default function ThemeToggle() {
  const [theme, setTheme] = useState<'light' | 'dark'>(() =>
    (document.documentElement.getAttribute('data-theme') as 'light' | 'dark') || 'light'
  );
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('admin-theme', theme);
  }, [theme]);
  return (
    <button className="btn ghost icon" onClick={() => setTheme(t => t === 'dark' ? 'light' : 'dark')} aria-label="Cambiar tema" title="Cambiar tema">
      {theme === 'dark' ? <IconSun /> : <IconMoon />}
    </button>
  );
}
