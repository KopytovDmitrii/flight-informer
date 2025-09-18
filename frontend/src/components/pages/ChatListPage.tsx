import React, { useState, useEffect } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { useAuthStore } from '../../store/useStore';
import { ChatListHeader } from '../organisms/ChatListHeader';
import { ChatListItem } from '../molecules/ChatListItem';
import styles from './ChatListPage.module.css';

interface Chat {
  id: string;
  airport: string;
  createdAt: string;
}

export const ChatListPage: React.FC = () => {
  const [chats, setChats] = useState<Chat[]>([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();
  const location = useLocation();
  const currentChatId = location.pathname.split('/').pop();
  const { user } = useAuthStore();

  useEffect(() => {
    const fetchChats = async () => {
      try {
        const mockChats: Chat[] = [
          { id: '1', airport: 'DXB', createdAt: '2023-10-15T10:30:00Z' },
          { id: '2', airport: 'LHR', createdAt: '2023-10-14T14:20:00Z' },
          { id: '3', airport: 'SIN', createdAt: '2023-10-13T09:15:00Z' },
        ];
        setChats(mockChats);
      } catch (error) {
        console.error('Failed to fetch chats:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchChats();
  }, []);

  const handleCreateChat = () => {
    const newChatId = Date.now().toString();
    navigate(`/chats/${newChatId}`);
  };

  const handleLogout = () => {
    navigate('/login');
  };

  return (
    <div className={styles.container}>
      <ChatListHeader
        userName={user?.name || 'User'}
        onCreateChat={handleCreateChat}
        onLogout={handleLogout}
      />
      <div>
        {loading ? (
          <p className={styles.loadingText}>Loading chats...</p>
        ) : chats.length === 0 ? (
          <p className={styles.emptyStateText}>No chats yet. Create your first chat!</p>
        ) : (
          chats.map(chat => (
            <ChatListItem
              key={chat.id}
              chat={chat}
              isActive={chat.id === currentChatId}
              onClick={() => navigate(`/chats/${chat.id}`)}
            />
          ))
        )}
      </div>
    </div>
  );
};
