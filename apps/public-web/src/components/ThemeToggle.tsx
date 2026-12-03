import { useEffect, useState } from 'react';

export default function ThemeToggle(){
  const [theme,setTheme]=useState<'light'|'dark'>('dark');
  const [mounted,setMounted]=useState(false);
  useEffect(()=>{
    const saved = (localStorage.getItem('theme') as 'light'|'dark'|null);
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    const t = saved || (prefersDark ? 'dark':'light');
    setTheme(t); document.documentElement.dataset.theme = t; setMounted(true);
  },[]);
  const toggle=()=>{
    const t = theme === 'light' ? 'dark' : 'light';
    setTheme(t); document.documentElement.dataset.theme = t; document.documentElement.classList.toggle('dark', t==='dark'); localStorage.setItem('theme', t);
  };
  if(!mounted) return <div className="h-8 w-8" />;
  const isDark = theme === 'dark';
  return (
    <button onClick={toggle} aria-label={isDark?'Cambiar a tema claro':'Cambiar a tema oscuro'} title="Cambiar tema" data-cursor-hover
      className="relative inline-flex size-8 items-center justify-center rounded hover:text-accent transition-colors">
      <svg className={`absolute size-5 transition-all ${isDark?'scale-0 rotate-90 opacity-0':'scale-100 rotate-0 opacity-100'}`} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>
      <svg className={`absolute size-5 transition-all ${isDark?'scale-100 rotate-0 opacity-100':'scale-0 -rotate-90 opacity-0'}`} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>
    </button>
  );
}
