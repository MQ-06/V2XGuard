import React, { useState } from 'react';
import { useSimulation } from '../context/SimulationContext';
import SimulationCanvas from './SimulationCanvas';
import MessageFeed from './MessageFeed';
import AlertPanel from './AlertPanel';
import AttackControls from './AttackControls';
import StatisticsPanel from './StatisticsPanel';
import './Dashboard.css';

const Dashboard = () => {
  const [isPaused, setIsPaused] = useState(false);
  const { connected, vehicles } = useSimulation();

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <div className="header-left">
          <span className="shield-icon">🛡️</span>
          <div className="header-text">
            <h1>V2XGuard Security Simulation</h1>
            <p className="subtitle">Real-time Vehicle-to-Everything Communication Monitor</p>
          </div>
        </div>
        <button className="pause-btn" onClick={() => setIsPaused(!isPaused)}>
          {isPaused ? 'Resume' : 'Pause'}
        </button>
      </header>
      
      <div className="dashboard-content">
        <div className="dashboard-left">
          <div className="simulation-section">
            <div className="section-header">
              <span className="section-icon">📡</span>
              <h2>Traffic Simulation</h2>
              <div className="live-indicator">
                <span className={`live-dot ${connected ? '' : 'disconnected'}`}></span>
                <span>{connected ? 'Live' : 'Connecting...'}</span>
                {vehicles && vehicles.length > 0 && (
                  <span style={{ marginLeft: '10px', fontSize: '0.75rem', opacity: 0.7 }}>
                    ({vehicles.length} vehicles)
                  </span>
                )}
              </div>
            </div>
            <SimulationCanvas />
            <div className="legend">
              <div className="legend-item">
                <div className="legend-color normal"></div>
                <span>Normal Vehicle</span>
              </div>
              <div className="legend-item">
                <div className="legend-color attack"></div>
                <span>Under Attack</span>
              </div>
              <div className="legend-item">
                <div className="legend-color suspicious"></div>
                <span>Suspicious</span>
              </div>
            </div>
          </div>
          <StatisticsPanel />
        </div>
        
        <div className="dashboard-right">
          <AttackControls />
          <AlertPanel />
          <MessageFeed />
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
