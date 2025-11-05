import React from 'react';
import { useSimulation } from '../context/SimulationContext';

const StatisticsPanel = () => {
  const { statistics, messages } = useSimulation();

  if (!statistics) {
    return null;
  }

  // Calculate encrypted messages (non-malicious messages)
  const encryptedMessages = messages?.filter(msg => !msg.malicious)?.length || 0;
  const attackAttempts = statistics.totalAlerts || 0;
  const threatsDetected = statistics.totalAlerts || 0;

  return (
    <div className="statistics-panel">
      <h3>Statistics</h3>
      <div className="stats-grid">
        <div className="stat-card encrypted">
          <span className="stat-icon">🔒</span>
          <div className="stat-value">{encryptedMessages}</div>
          <div className="stat-label">Encrypted Messages</div>
        </div>
        <div className="stat-card attacks">
          <span className="stat-icon">🔓</span>
          <div className="stat-value">{attackAttempts}</div>
          <div className="stat-label">Attack Attempts</div>
        </div>
        <div className="stat-card threats">
          <span className="stat-icon">📊</span>
          <div className="stat-value">{threatsDetected}</div>
          <div className="stat-label">Threats Detected</div>
        </div>
      </div>
    </div>
  );
};

export default StatisticsPanel;
