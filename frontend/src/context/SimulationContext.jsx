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
  const [isPaused, setIsPaused] = useState(false);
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
      } else if (data.type === 'attack_status') {
        const attackStatus = data.data;
        if (attackStatus.status === 'started') {
          setActiveAttacks(prev => {
            if (!prev.includes(attackStatus.attack_type)) {
              return [...prev, attackStatus.attack_type];
            }
            return prev;
          });
        } else if (attackStatus.status === 'stopped') {
          setActiveAttacks(prev => prev.filter(a => a !== attackStatus.attack_type));
        }
        console.log('🎯 Attack status:', attackStatus);
      } else if (data.type === 'simulation_status') {
        setIsPaused(data.data.paused || false);
        console.log('⏸️ Simulation paused:', data.data.paused);
      }
    }
  });

  const startAttack = (attackType) => {
    console.log('🚀 Starting attack:', attackType);
    if (connected) {
      sendMessage({ type: 'start_attack', attack_type: attackType });
    } else {
      console.warn('⚠️ Not connected, cannot start attack');
    }
  };

  const stopAttack = (attackType) => {
    console.log('🛑 Stopping attack:', attackType);
    if (connected) {
      sendMessage({ type: 'stop_attack', attack_type: attackType });
    } else {
      console.warn('⚠️ Not connected, cannot stop attack');
    }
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
      connected,
      isPaused,
      setIsPaused,
      sendMessage
    }}>
      {children}
    </SimulationContext.Provider>
  );
};

