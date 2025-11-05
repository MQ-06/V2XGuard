import React from 'react';
import { useSimulation } from '../context/SimulationContext';

const MessageFeed = () => {
  const { messages } = useSimulation();
  const safeMessages = messages || [];

  return (
    <div className="message-feed">
      <h3>📡 V2X Messages</h3>
      <div className="message-list">
        {safeMessages.slice(-20).reverse().map((msg, idx) => (
          <div
            key={idx}
            className={`message-item ${msg.malicious ? 'malicious' : ''}`}
          >
            <div className="message-header">
              <div className="message-sender">
                {msg.vehicle_id?.substring(0, 4) || 'UNK'} → {msg.message_type || 'Broadcast'}
              </div>
              <div className="message-type">{msg.message_type === 'BSM' ? 'BSM' : 'V2X'}</div>
            </div>
            <div className="message-time">{new Date(msg.timestamp || Date.now()).toLocaleTimeString()}</div>
            <span className="padlock-icon">🔒</span>
          </div>
        ))}
        {safeMessages.length === 0 && (
          <div className="no-alerts">No messages yet</div>
        )}
      </div>
    </div>
  );
};

export default MessageFeed;
