import React from 'react';
import { Title } from '../atoms/Title';
import { Description } from '../atoms/Description';
import { GoogleButton } from '../atoms/GoogleButton';
import { Terms } from '../atoms/Terms';
import styles from './LoginCard.module.css';

interface LoginCardProps {
  onGoogleLogin: () => void;
}

export const LoginCard: React.FC<LoginCardProps> = ({ onGoogleLogin }) => {
  return (
    <div className={styles.card}>
      <Title text="Flight Informer" />
      <Description text="Sign in with your Google account to get flight information" />
      <GoogleButton onClick={onGoogleLogin} />
      <Terms text="By signing in, you agree to our Privacy Policy" />
    </div>
  );
};
