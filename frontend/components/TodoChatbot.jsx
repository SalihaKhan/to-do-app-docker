// components/TodoChatbot.jsx
import React, { useState, useEffect, useRef } from 'react';
import { apiRequest } from '../lib/api';
import './TodoChatbot.css';

const TodoChatbot = ({ userId, userName }) => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([
    { id: 1, text: `Hi ${userName || 'there'}! I'm your task assistant. How can I help with your tasks today?`, sender: 'assistant', timestamp: new Date() }
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const messagesEndRef = useRef(null);

  // Scroll to bottom of messages
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    // Add user message
    const userMessage = {
      id: Date.now(),
      text: inputValue,
      sender: 'user',
      timestamp: new Date()
    };
    
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);
    setError(null);

    try {
      // Call the chat API using the API utility
      const data = await apiRequest(`/api/v1/chat/${userId}`, {
        method: 'POST',
        body: JSON.stringify({
          message: inputValue,
          conversation_id: null // Optional, will create new if not provided
        })
      });
      
      // Add assistant message
      const assistantMessage = {
        id: Date.now() + 1,
        text: data.response || "I'm having trouble processing that request. Could you try rephrasing?",
        sender: 'assistant',
        timestamp: new Date()
      };
      
      setMessages(prev => [...prev, assistantMessage]);
    } catch (err) {
      setError('Failed to send message. Please try again.');
      console.error('Chat error:', err);
      
      // Add error message
      const errorMessage = {
        id: Date.now() + 1,
        text: "Sorry, I'm having trouble connecting right now. Please try again in a moment.",
        sender: 'assistant',
        isError: true,
        timestamp: new Date()
      };
      
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const toggleChat = () => {
    setIsOpen(!isOpen);
  };

  const formatTime = (date) => {
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <>
      {/* Floating Chat Button */}
      <button
        className={`chatbot-float-button ${isOpen ? 'hidden' : ''}`}
        onClick={toggleChat}
        aria-label="Open task assistant"
        title="Task Assistant"
      >
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M21 15C21 15.5304 20.7893 16.0391 20.4142 16.4142C20.0391 16.7893 19.5304 17 19 17H17L14.25 20.75C14.167 20.8688 14.0588 20.9678 13.9338 21.0397C13.8089 21.1116 13.6703 21.1546 13.528 21.1657C13.3858 21.1768 13.2436 21.1557 13.1117 21.1041C12.9799 21.0525 12.862 20.9719 12.7667 20.8683L10.22 18H5C4.46957 18 3.96086 17.7893 3.58579 17.4142C3.21071 17.0391 3 16.5304 3 16V6C3 5.46957 3.21071 4.96086 3.58579 4.58579C3.96086 4.21071 4.46957 4 5 4H19C19.5304 4 20.0391 4.21071 20.4142 4.58579C20.7893 4.96086 21 5.46957 21 6V15Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
          <path d="M18 9L12 9M12 9L6 9M12 9V15M12 9V3" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
        </svg>
      </button>

      {/* Chat Modal */}
      {isOpen && (
        <div className="chatbot-modal-overlay" onClick={(e) => e.target === e.currentTarget && toggleChat()}>
          <div className="chatbot-modal" role="dialog" aria-labelledby="chatbot-title" aria-modal="true">
            <div className="chatbot-header">
              <h2 id="chatbot-title">Task Assistant</h2>
              <button 
                className="chatbot-close-button" 
                onClick={toggleChat}
                aria-label="Close chat"
              >
                ×
              </button>
            </div>
            
            <div className="chatbot-messages-container">
              {messages.map((message) => (
                <div 
                  key={message.id} 
                  className={`message-bubble ${message.sender}-message`}
                  aria-live={message.sender === 'assistant' ? 'polite' : 'off'}
                >
                  <div className="message-content">
                    {message.isError ? (
                      <span className="error-message">{message.text}</span>
                    ) : (
                      <p>{message.text}</p>
                    )}
                  </div>
                  <div className="message-timestamp" aria-hidden="true">
                    {formatTime(message.timestamp)}
                  </div>
                </div>
              ))}
              
              {isLoading && (
                <div className="message-bubble assistant-message loading-message">
                  <div className="typing-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                </div>
              )}
              
              <div ref={messagesEndRef} />
            </div>
            
            {error && (
              <div className="chatbot-error" role="alert">
                {error}
              </div>
            )}
            
            <form onSubmit={handleSubmit} className="chatbot-input-form">
              <input
                type="text"
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                placeholder="Ask me to add, list, or manage your tasks..."
                disabled={isLoading}
                aria-label="Type your task request"
                autoComplete="off"
              />
              <button 
                type="submit" 
                disabled={!inputValue.trim() || isLoading}
                aria-label="Send message"
              >
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M22 2L11 13M22 2L15 22L11 13M11 13L2 9L22 2" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
                </svg>
              </button>
            </form>
          </div>
        </div>
      )}
    </>
  );
};

export default TodoChatbot;