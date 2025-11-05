import { useState, useEffect } from 'react';

export const useSimulation = () => {
  const [isRunning, setIsRunning] = useState(false);
  const [simulationSpeed, setSimulationSpeed] = useState(1.0);

  const startSimulation = () => {
    setIsRunning(true);
  };

  const stopSimulation = () => {
    setIsRunning(false);
  };

  const setSpeed = (speed) => {
    setSimulationSpeed(Math.max(0.1, Math.min(5.0, speed)));
  };

  return {
    isRunning,
    simulationSpeed,
    startSimulation,
    stopSimulation,
    setSpeed
  };
};

