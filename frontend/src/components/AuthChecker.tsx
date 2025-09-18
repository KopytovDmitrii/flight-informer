import { useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import { useAuthStore } from '../store/useStore';

interface AuthCheckerProps {
  children: React.ReactNode;
}

export const AuthChecker: React.FC<AuthCheckerProps> = ({ children }) => {
  const { setAuthenticated, setUnauthenticated } = useAuthStore();
  const location = useLocation();

  useEffect(() => {
    const checkAuth = async () => {
      if (import.meta.env.VITE_AUTH_DISABLED === 'true') {
        setAuthenticated({
          id: 'dev-user',
          email: 'dev-user@example.com',
          name: 'Dev User',
          picture: '',
        });
        return;
      }
      try {
        const response = await fetch('/auth/v1/me', { credentials: 'include' });
        if (response.ok) {
          const user = await response.json();
          setAuthenticated(user);
        } else {
          setUnauthenticated();
        }
      } catch (error) {
        setUnauthenticated();
      }
    };

    checkAuth();
  }, [setAuthenticated, setUnauthenticated, location.pathname]);

  return <>{children}</>;
};