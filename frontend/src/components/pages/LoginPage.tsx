import React, { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuthStore } from '../../store/useStore';
import { LoginCard } from '../molecules/LoginCard';
import styles from './LoginPage.module.css';

export const LoginPage: React.FC = () => {
  const { isAuthenticated } = useAuthStore();
  const navigate = useNavigate();

  useEffect(() => {
    if (isAuthenticated) {
      navigate('/chats');
    }
  }, [isAuthenticated, navigate]);

  const handleGoogleLogin = () => {
    window.location.href = '/auth/v1/login';
  };

  return (
    <div className={styles.container}>
      <LoginCard onGoogleLogin={handleGoogleLogin} />
    </div>
  );
};
