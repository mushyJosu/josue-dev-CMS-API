import { Navigate, Route, Routes } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import AppShell from './components/layout/AppShell';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Posts from './pages/Posts';
import HomePage from './pages/HomePage';
import Preview from './pages/Preview';
import Settings from './pages/Settings';

function Protected({ children }: { children: JSX.Element }) {
  const { isAuth } = useAuth();
  if (!isAuth) return <Navigate to="/login" replace />;
  return children;
}
function Page({ children }: { children: JSX.Element }) {
  return <Protected><AppShell>{children}</AppShell></Protected>;
}

function AppRoutes() {
  const { isAuth } = useAuth();
  return (
    <Routes>
      <Route path="/login" element={isAuth ? <Navigate to="/" /> : <Login />} />
      <Route path="/" element={<Page><Dashboard /></Page>} />
      <Route path="/inicio" element={<Page><HomePage /></Page>} />
      <Route path="/posts" element={<Page><Posts /></Page>} />
      <Route path="/preview" element={<Page><Preview /></Page>} />
      <Route path="/configuracion" element={<Page><Settings /></Page>} />
      <Route path="/landing" element={<Navigate to="/inicio" replace />} />
      <Route path="/blogs" element={<Navigate to="/configuracion" replace />} />
      <Route path="/build" element={<Navigate to="/preview" replace />} />
      <Route path="*" element={<Navigate to="/" />} />
    </Routes>
  );
}

export default function App() {
  return <AuthProvider><AppRoutes /></AuthProvider>;
}
