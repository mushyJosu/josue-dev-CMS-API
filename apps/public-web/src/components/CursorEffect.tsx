import { useEffect, useState } from 'react';

export default function CursorEffect(){
  const [pos,setPos]=useState({x:-100,y:-100});
  const [ring,setRing]=useState({x:-100,y:-100});
  const [hover,setHover]=useState(false);
  const [down,setDown]=useState(false);
  const [enabled,setEnabled]=useState(false);
  useEffect(()=>{
    const fine = window.matchMedia('(pointer:fine)').matches;
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(!fine || reduce) return;
    setEnabled(true);
    document.body.classList.add('cursor-fx');
    let rx=-100, ry=-100, tx=-100, ty=-100, raf=0;
    const move=(e:MouseEvent)=>{ tx=e.clientX; ty=e.clientY; setPos({x:tx,y:ty}); };
    const loop=()=>{ rx += (tx-rx)*0.18; ry += (ty-ry)*0.18; setRing({x:rx,y:ry}); raf=requestAnimationFrame(loop); };
    const over=(e:MouseEvent)=>{ const t=e.target as HTMLElement; if(t.closest('a,button,[role="button"],[data-cursor-hover],input,textarea,select')) setHover(true); };
    const out=()=>setHover(false);
    const md=()=>setDown(true); const mu=()=>setDown(false);
    window.addEventListener('mousemove',move);
    document.addEventListener('mouseover',over);
    document.addEventListener('mouseout',out);
    window.addEventListener('mousedown',md);
    window.addEventListener('mouseup',mu);
    raf=requestAnimationFrame(loop);
    return ()=>{ document.body.classList.remove('cursor-fx'); window.removeEventListener('mousemove',move); document.removeEventListener('mouseover',over); document.removeEventListener('mouseout',out); window.removeEventListener('mousedown',md); window.removeEventListener('mouseup',mu); cancelAnimationFrame(raf); };
  },[]);
  if(!enabled) return null;
  const size = hover?40:28;
  return (
    <>
      <div style={{left:pos.x,top:pos.y, backgroundColor:'var(--accent)'}} className={`pointer-events-none fixed z-[100] h-2 w-2 -translate-x-1/2 -translate-y-1/2 rounded-full transition-transform duration-100 ${down?'scale-50':'scale-100'}`} />
      <div style={{left:ring.x,top:ring.y,width:size,height:size, borderColor:'var(--accent)'}} className={`pointer-events-none fixed z-[99] -translate-x-1/2 -translate-y-1/2 rounded-full border transition-[width,height,background-color] duration-200 ${hover?'bg-[color:color-mix(in_srgb,var(--accent)_15%,transparent)]':''} ${down?'scale-90':''}`} />
    </>
  );
}
