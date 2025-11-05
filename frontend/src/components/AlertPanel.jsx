import React from 'react';
import { useSimulation } from '../context/SimulationContext';

const AlertPanel = () => {
  const { alerts } = useSimulation();
  const safeAlerts = alerts || [];

  return (
    <div className="alert-panel">
      <h3>⚠️ Security Alerts</h3>
      <div className="alert-list">
        {safeAlerts.length === 0 ? (
          <div className="no-alerts">No threats detected</div>
        ) : (
          safeAlerts.slice(-10).reverse().map((alert, idx) => (
            <div
              key={idx}
              className={`alert-item ${alert.severity === 'high' ? 'high' : 'warning'}`}
            >
              <div className="alert-header">
                <span className="alert-type">{alert.detection_method || 'Unknown Threat'}</span>
                <span className="alert-time">{new Date(alert.timestamp || Date.now()).toLocaleTimeString()}</span>
              </div>
              <div className="alert-body">
                <div>Message ID: {alert.message_id || 'N/A'}</div>
                {alert.is_anomaly && <div className="anomaly-badge">Anomaly Detected</div>}
                {alert.violations && (
                  <div className="violations">
                    Violations: {alert.violations.join(', ')}
                  </div>
                )}
                {alert.confidence && (
                  <div>Confidence: {(alert.confidence * 100).toFixed(1)}%</div>
                )}
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default AlertPanel;
