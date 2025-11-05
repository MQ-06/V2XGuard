import React, { useEffect, useRef } from 'react';
import { useSimulation } from '../context/SimulationContext';
import { useCanvas } from '../hooks/useCanvas';

const SimulationCanvas = () => {
  const canvasRef = useRef(null);
  const { vehicles, infrastructure } = useSimulation();
  const { drawScene } = useCanvas(canvasRef);
  const safeVehicles = vehicles || [];
  const safeInfrastructure = infrastructure || { traffic_lights: [], rsus: [] };

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) {
      console.log('⚠️ Canvas not ready');
      return;
    }

    let animationId;
    const animate = () => {
      drawScene(safeVehicles, safeInfrastructure);
      animationId = requestAnimationFrame(animate);
    };

    animate();
    
    return () => {
      if (animationId) {
        cancelAnimationFrame(animationId);
      }
    };
  }, [safeVehicles, safeInfrastructure, drawScene]);

  return (
    <div className="simulation-canvas-container">
      <canvas
        ref={canvasRef}
        width={1000}
        height={800}
        className="simulation-canvas"
      />
    </div>
  );
};

export default SimulationCanvas;

