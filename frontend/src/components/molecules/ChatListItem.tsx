import React from 'react';
import styles from './ChatListItem.module.css';

interface Chat {
  id: string;
  airport: string;
  createdAt: string;
}

interface ChatListItemProps {
  chat: Chat;
  isActive: boolean;
  onClick: () => void;
}

export const ChatListItem: React.FC<ChatListItemProps> = ({ chat, isActive, onClick }) => {
  return (
    <div
      onClick={onClick}
      className={`${styles.chatItem} ${isActive ? styles.activeChat : ''}`}
    >
      <div className={styles.chatHeader}>
        <span>Chat {new Date(chat.createdAt).toLocaleDateString()}</span>
        <span className={styles.airportTag}>{chat.airport}</span>
      </div>
      <p className={styles.chatPreview}>Last message preview...</p>
    </div>
  );
};
