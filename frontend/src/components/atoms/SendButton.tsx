import React from 'react';
import styles from './SendButton.module.css';

interface SendButtonProps {
  onClick: () => void;
  disabled: boolean;
  isLoading: boolean;
}

export const SendButton: React.FC<SendButtonProps> = ({ onClick, disabled, isLoading }) => {
  return (
    <button
      className={styles.sendButton}
      onClick={onClick}
      disabled={disabled}
    >
      {isLoading ? 'Sending...' : 'Send'}
    </button>
  );
};
