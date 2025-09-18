import { Routes, Route, Navigate } from 'react-router-dom';
import { Login } from './pages/Login';
import { ChatList } from './pages/ChatList';
import { Chat } from './pages/Chat';
import { ProtectedRoute } from './components/ProtectedRoute';
import { AuthChecker } from './components/AuthChecker'; // New import
import styles from './App.module.css';

function App() {
  return (
    
      <AuthChecker> {/* Wrap Routes with AuthChecker */}
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/" element={<Navigate to="/chats" replace />} />
          <Route 
            path="/chats"
            element={
              <ProtectedRoute>
                <div className={styles.appContainer}>
                  <ChatList />
                  <div className={styles.chatContainer}>
                    <div className={styles.emptyChatState}>
                      <h2>Select a chat or create a new one</h2>
                    </div>
                  </div>
                </div>
              </ProtectedRoute>
            }
          />
          <Route
            path="/chats/:id"
            element={
              <ProtectedRoute>
                <div className={styles.appContainer}>
                  <ChatList />
                  <div className={styles.chatContainer}>
                    <Chat />
                  </div>
                </div>
              </ProtectedRoute>
            }
          />
        </Routes>
      </AuthChecker>
    
  );
}

export default App;