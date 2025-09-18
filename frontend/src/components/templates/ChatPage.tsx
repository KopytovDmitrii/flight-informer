import React, { useState, useRef, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { ChatHeader } from '../molecules/ChatHeader';
import { MessageList } from '../organisms/MessageList';
import { ChatInput } from '../molecules/ChatInput';
import styles from './ChatPage.module.css';

interface Message {
  id: string;
  role: 'user' | 'assistant' | 'system';
  text: string;
  createdAt: string;
}

const airports = [
  { code: 'DXB', name: 'Dubai International Airport' },
  { code: 'LHR', name: 'London Heathrow Airport' },
  { code: 'CDG', name: 'Paris Charles de Gaulle Airport' },
  { code: 'SIN', name: 'Singapore Changi Airport' },
  { code: 'HKG', name: 'Hong Kong International Airport' },
  { code: 'AMS', name: 'Amsterdam Schiphol Airport' },
];

export const ChatPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputText, setInputText] = useState('');
  const [selectedAirport, setSelectedAirport] = useState('DXB');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSendMessage = async () => {
    if (!inputText.trim() || isLoading) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      text: inputText,
      createdAt: new Date().toISOString(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInputText('');
    setIsLoading(true);

    setTimeout(() => {
      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        text: `I can help you with information about flights at ${selectedAirport}. You asked: "${inputText}". This is a simulated response as we're in development mode.`,
        createdAt: new Date().toISOString(),
      };

      setMessages((prev) => [...prev, assistantMessage]);
      setIsLoading(false);
    }, 1000);
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const airportName =
    airports.find((a) => a.code === selectedAirport)?.name || 'Unknown Airport';

  return (
    <div className={styles.chatContainer}>
      <ChatHeader chatId={id || ''} airportName={airportName} />
      <MessageList messages={messages} isLoading={isLoading} />
      <div ref={messagesEndRef} />
      <ChatInput
        airports={airports}
        selectedAirport={selectedAirport}
        onAirportChange={setSelectedAirport}
        inputValue={inputText}
        onInputChange={setInputText}
        onKeyPress={handleKeyPress}
        onSendMessage={handleSendMessage}
        isLoading={isLoading}
      />
    </div>
  );
};
