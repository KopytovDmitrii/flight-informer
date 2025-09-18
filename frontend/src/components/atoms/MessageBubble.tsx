import React from 'react';
import styles from './MessageBubble.module.css';

interface MessageBubbleProps {
  role: 'user' | 'assistant';
  text: string;
  time: string;
}

export const MessageBubble: React.FC<MessageBubbleProps> = ({ role, text, time }) => {
  return (
    <div
      className={role === 'user' ? styles.messageContainer : styles.messageContainerAssistant}
    >
      <div
        className={role === 'user' ? styles.messageBubble : styles.messageBubbleAssistant}
      >
        <div className={styles.messageRole}>
          {role === 'user' ? 'You' : 'Assistant'}
        </div>
        <div className={styles.messageText}>{text}</div>
        <div className={styles.messageTime}>{time}</div>
      </div>
    </div>
  );
};
