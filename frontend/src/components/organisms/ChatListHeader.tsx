import React from 'react';
import { WelcomeMessage } from '../atoms/WelcomeMessage';
import { NewChatButton } from '../atoms/NewChatButton';
import { LogoutButton } from '../atoms/LogoutButton';
import styles from './ChatListHeader.module.css';

interface ChatListHeaderProps {
  userName: string;
  onCreateChat: () => void;
  onLogout: () => void;
}

export const ChatListHeader: React.FC<ChatListHeaderProps> = ({
  userName,
  onCreateChat,
  onLogout,
}) => {
  return (
    <div className={styles.header}>
      <WelcomeMessage name={userName} />
      <div className={styles.headerMain}>
        <div className={styles.title}>Chats</div>
        <div>
          <NewChatButton onClick={onCreateChat} />
          <LogoutButton onClick={onLogout} />
        </div>
      </div>
    </div>
  );
};
