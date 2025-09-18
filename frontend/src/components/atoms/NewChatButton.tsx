import React from 'react';
import styles from './NewChatButton.module.css';

interface NewChatButtonProps {
  onClick: () => void;
}

export const NewChatButton: React.FC<NewChatButtonProps> = ({ onClick }) => {
  return (
    <button onClick={onClick} className={styles.newChatButton}>
      + New Chat
    </button>
  );
};
