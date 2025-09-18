import { create } from 'zustand';

interface AuthState {
  isAuthenticated: boolean;
  user: {
    id: string;
    email: string;
    name: string;
    picture: string;
  } | null;
  setAuthenticated: (user: AuthState['user']) => void;
  setUnauthenticated: () => void;
}

export const useAuthStore = create<AuthState>()((set) => ({
  isAuthenticated: false,
  user: null,
  setAuthenticated: (user) => set({ isAuthenticated: true, user }),
  setUnauthenticated: () => set({ isAuthenticated: false, user: null })
}));

interface ChatState {
  currentChatId: string | null;
  airport: string;
  setCurrentChat: (chatId: string) => void;
  setAirport: (airport: string) => void;
}

export const useChatStore = create<ChatState>()((set) => ({
  currentChatId: null,
  airport: 'DXB',
  setCurrentChat: (chatId) => set({ currentChatId: chatId }),
  setAirport: (airport) => set({ airport })
}));