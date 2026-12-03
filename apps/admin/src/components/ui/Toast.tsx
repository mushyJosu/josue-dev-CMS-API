import { useEffect } from 'react';
export type ToastMsg = { type: 'success'|'error'|'info'; text: string } | null;
export default function Toast({ msg, onClose }: { msg: ToastMsg; onClose: () => void }) {
  useEffect(() => { if (!msg) return; const t = setTimeout(onClose, 3200); return () => clearTimeout(t); }, [msg, onClose]);
  if (!msg) return null;
  return <div className={`toast toast-${msg.type}`} role="status" aria-live="polite">{msg.text}</div>;
}
