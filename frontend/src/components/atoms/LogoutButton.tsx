import React from 'react';
import styles from './LogoutButton.module.css';

interface LogoutButtonProps {
  onClick: () => void;
}

export const LogoutButton: React.FC<LogoutButtonProps> = ({ onClick }) => {
  return (
    <button onClick={onClick} className={styles.logoutButton}>
      Logout
    </button>
  );
};
