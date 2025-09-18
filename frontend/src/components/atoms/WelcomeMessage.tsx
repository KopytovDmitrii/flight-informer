import React from 'react';
import styles from './WelcomeMessage.module.css';

interface WelcomeMessageProps {
  name: string;
}

export const WelcomeMessage: React.FC<WelcomeMessageProps> = ({ name }) => {
  return <div className={styles.welcomeMessage}>Welcome, {name}!</div>;
};
