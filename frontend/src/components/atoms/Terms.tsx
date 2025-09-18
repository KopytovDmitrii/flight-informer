import React from 'react';
import styles from './Terms.module.css';

interface TermsProps {
  text: string;
}

export const Terms: React.FC<TermsProps> = ({ text }) => {
  return <p className={styles.terms}>{text}</p>;
};
