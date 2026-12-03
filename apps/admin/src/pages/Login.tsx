import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function Login() {
  const { login } = useAuth();
  const nav = useNavigate();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setError(''); setLoading(true);
    try { await login(username, password); nav('/'); }
    catch (err: any) { setError(err.message || 'Error de autenticación'); }
    finally { setLoading(false); }
  };
  return (
    <div className="login-wrap">
      <div className="card login-card">
        <div className="login-brand">
          <div className="brand-mark">JD</div>
          <div><div className="brand-title">Josue Dev</div><div className="brand-sub">Panel de administración</div></div>
        </div>
        <h1>Bienvenido</h1>
        <p>Inicia sesión para gestionar contenido, métricas y publicaciones.</p>
        {error && <div className="error" style={{ marginBottom: 14 }}>{error}</div>}
        <form onSubmit={submit}>
          <div className="field"><label>Usuario</label><input value={username} onChange={e => setUsername(e.target.value)} autoComplete="username" /></div>
          <div className="field"><label>Contraseña</label><input type="password" value={password} onChange={e => setPassword(e.target.value)} autoComplete="current-password" /></div>
          <button className="btn" disabled={loading} style={{ width: '100%', justifyContent: 'center' }}>{loading ? 'Ingresando...' : 'Ingresar al panel'}</button>
        </form>
      </div>
    </div>
  );
}
