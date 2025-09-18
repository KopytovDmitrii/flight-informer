import React from 'react';
import styles from './GoogleButton.module.css';

interface GoogleButtonProps {
  onClick: () => void;
}

export const GoogleButton: React.FC<GoogleButtonProps> = ({ onClick }) => {
  return (
    <button onClick={onClick} className={styles.googleButton}>
      Sign in with Google
    </button>
  );
};
