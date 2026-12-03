import { useEffect } from 'react';
import { BLOG_ID, METRICS } from '../lib/api';

function getVisitorId(){
  let id = localStorage.getItem('visitor_id');
  if(!id){ id = (crypto.randomUUID ? crypto.randomUUID() : Math.random().toString(36).slice(2)+Date.now().toString(36)); localStorage.setItem('visitor_id', id); }
  return id.replace(/[^a-zA-Z0-9-]/g,'').slice(0,64) || 'visitor-0001';
}

export default function VisitTracker(){
  useEffect(()=>{
    const payload = { blog_id: BLOG_ID, page_path: window.location.pathname || '/', visitor_id: getVisitorId() };
    fetch(`${metricsBase()}/api/v1/visits`, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)}).catch(()=>{});
  },[typeof window !== 'undefined' ? window.location.pathname : '']);
  return null;
}
