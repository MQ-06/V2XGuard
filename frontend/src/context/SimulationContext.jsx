import React, { createContext, useContext, useState, useEffect } from 'react';
import { useWebSocket } from '../hooks/useWebSocket';

const SimulationContext = createContext();

export const useSimulation = () => {
  const context = useContext(SimulationContext);
  if (!context) {
    throw new Error('useSimulation must be used within SimulationProvider');
  }
  return context;
};

export const SimulationProvider = ({ children }) => {
  const [vehicles, setVehicles] = useState([]);
  const [messages, setMessages] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [infrastructure, setInfrastructure] = useState({ traffic_lights: [], rsus: [] });
  const [activeAttacks, setActiveAttacks] = useState([]);
  const [statistics, setStatistics] = useState({
    totalVehicles: 0,
    totalMessages: 0,
    totalAlerts: 0,
    activeAttacks: 0
  });

  const { sendMessage, connected } = useWebSocket({
    onMessage: (data) => {
      console.log('🔄 Context received:', data.type);
      if (data.type === 'vehicle_update') {
        console.log('📊 Vehicles:', data.data?.vehicles?.length || 0, data.data?.vehicles);
        setVehicles(data.data.vehicles || []);
      } else if (data.type === 'v2x_message') {
        setMessages(prev => [...prev, data.data].slice(-100));
        setStatistics(prev => ({
          ...prev,
          totalMessages: prev.totalMessages + 1
        }));
      } else if (data.type === 'security_alert') {
        setAlerts(prev => [...prev, { ...data.data, timestamp: new Date() }].slice(-50));
        setStatistics(prev => ({
          ...prev,
          totalAlerts: prev.totalAlerts + 1
        }));
      } else if (data.type === 'infrastructure_update') {
        setInfrastructure(data.data);
      }
    }
  });

  const startAttack = (attackType) => {
    sendMessage({ type: 'start_attack', attack_type: attackType });
    setActiveAttacks(prev => [...prev, attackType]);
    setStatistics(prev => ({
      ...prev,
      activeAttacks: prev.activeAttacks + 1
    }));
  };

  const stopAttack = (attackType) => {
    sendMessage({ type: 'stop_attack', attack_type: attackType });
    setActiveAttacks(prev => prev.filter(a => a !== attackType));
    setStatistics(prev => ({
      ...prev,
      activeAttacks: Math.max(0, prev.activeAttacks - 1)
    }));
  };

  useEffect(() => {
    setStatistics(prev => ({
      ...prev,
      totalVehicles: vehicles.length
    }));
  }, [vehicles]);

  return (
    <SimulationContext.Provider value={{
      vehicles,
      messages,
      alerts,
      infrastructure,
      activeAttacks,
      statistics,
      startAttack,
      stopAttack,
      connected
    }}>
      {children}
    </SimulationContext.Provider>
  );
};

