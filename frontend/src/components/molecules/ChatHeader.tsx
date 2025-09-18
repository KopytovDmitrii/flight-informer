import React from 'react';
import styles from './ChatHeader.module.css';

interface ChatHeaderProps {
  chatId: string;
  airportName: string;
}

export const ChatHeader: React.FC<ChatHeaderProps> = ({ chatId, airportName }) => {
  return (
    <div className={styles.chatHeader}>
      <h3>Chat #{chatId.slice(0, 8)} - {airportName}</h3>
    </div>
  );
};
