import React from 'react';
import { AirportSelector } from '../atoms/AirportSelector';
import { MessageInput } from '../atoms/MessageInput';
import { SendButton } from '../atoms/SendButton';
import styles from './ChatInput.module.css';

interface Airport {
  code: string;
  name: string;
}

interface ChatInputProps {
  airports: Airport[];
  selectedAirport: string;
  onAirportChange: (value: string) => void;
  inputValue: string;
  onInputChange: (value: string) => void;
  onKeyPress: (e: React.KeyboardEvent) => void;
  onSendMessage: () => void;
  isLoading: boolean;
}

export const ChatInput: React.FC<ChatInputProps> = ({
  airports,
  selectedAirport,
  onAirportChange,
  inputValue,
  onInputChange,
  onKeyPress,
  onSendMessage,
  isLoading,
}) => {
  return (
    <div className={styles.inputArea}>
      <div className={styles.inputControls}>
        <AirportSelector
          airports={airports}
          selectedAirport={selectedAirport}
          onChange={onAirportChange}
        />
        <div className={styles.inputRow}>
          <MessageInput
            value={inputValue}
            onChange={onInputChange}
            onKeyPress={onKeyPress}
            disabled={isLoading}
          />
          <SendButton
            onClick={onSendMessage}
            disabled={isLoading || !inputValue.trim()}
            isLoading={isLoading}
          />
        </div>
      </div>
      <div className={styles.hintText}>
        Press Enter to send, Shift+Enter for new line
      </div>
    </div>
  );
};
