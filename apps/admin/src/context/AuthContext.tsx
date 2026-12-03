import { createContext, useContext, useEffect, useState } from 'react';
import { auth } from '../api/client';
import { tokens } from '../api/config';

type Ctx = { isAuth: boolean; login: (u: string, p: string) => Promise<void>; logout: () => void; };
const AuthCtx = createContext<Ctx>({} as Ctx);
export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [isAuth, setIsAuth] = useState(!!tokens.cms);
  useEffect(() => { setIsAuth(!!tokens.cms); }, []);
  const login = async (u: string, p: string) => {
    const r = await auth.login(u, p);
    let m = r.access_token; let b = r.access_token;
    try { m = (await auth.loginMetrics(u, p)).access_token; } catch {}
    tokens.set(r.access_token, m, b);
    setIsAuth(true);
  };
  const logout = () => { tokens.clear(); setIsAuth(false); };
  return <AuthCtx.Provider value={{ isAuth, login, logout }}>{children}</AuthCtx.Provider>;
}
export const useAuth = () => useContext(AuthCtx);
