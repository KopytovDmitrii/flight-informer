import React from 'react';
import { MessageBubble } from '../atoms/MessageBubble';
import styles from './MessageList.module.css';

interface Message {
  id: string;
  role: 'user' | 'assistant' | 'system';
  text: string;
  createdAt: string;
}

interface MessageListProps {
  messages: Message[];
  isLoading: boolean;
}

export const MessageList: React.FC<MessageListProps> = ({ messages, isLoading }) => {
  return (
    <div className={styles.messagesContainer}>
      {messages.length === 0 ? (
        <div className={styles.emptyState}>
          <h2 className={styles.emptyStateTitle}>Ask about flights</h2>
          <p className={styles.emptyStateDescription}>
            You can ask questions like:
          </p>
          <ul className={styles.exampleList}>
            <li>What flights are arriving from Germany today?</li>
            <li>How many flights depart to the USA this week?</li>
            <li>Which airlines fly to Paris from here?</li>
          </ul>
        </div>
      ) : (
        messages.map(message => (
          <MessageBubble
            key={message.id}
            role={message.role as 'user' | 'assistant'}
            text={message.text}
            time={new Date(message.createdAt).toLocaleTimeString()}
          />
        ))
      )}
      {isLoading && (
        <div className={styles.loadingContainer}>
          <div className={styles.loadingBubble}>
            <div className={styles.messageRole}>Assistant</div>
            <div>Thinking...</div>
          </div>
        </div>
      )}
    </div>
  );
};
