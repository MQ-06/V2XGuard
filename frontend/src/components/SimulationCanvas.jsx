import React, { useEffect, useRef, useState, useCallback } from 'react';
import { useSimulation } from '../context/SimulationContext';
import { useCanvas } from '../hooks/useCanvas';

const SimulationCanvas = () => {
  const canvasRef = useRef(null);
  const { vehicles, infrastructure } = useSimulation();
  const { drawScene } = useCanvas(canvasRef);
  const safeVehicles = vehicles || [];
  const safeInfrastructure = infrastructure || { traffic_lights: [], rsus: [] };
  const [hoveredVehicle, setHoveredVehicle] = useState(null);
  const [mousePosition, setMousePosition] = useState({ x: 0, y: 0 });

  // Find vehicle at mouse position
  const getVehicleAtPosition = useCallback((x, y) => {
    const vehicleWidth = 40;
    const vehicleHeight = 20;
    
    for (const vehicle of safeVehicles) {
      const left = vehicle.x - vehicleWidth / 2;
      const right = vehicle.x + vehicleWidth / 2;
      const top = vehicle.y - vehicleHeight / 2;
      const bottom = vehicle.y + vehicleHeight / 2;
      
      if (x >= left && x <= right && y >= top && y <= bottom) {
        return vehicle;
      }
    }
    return null;
  }, [safeVehicles]);

  // Handle mouse move
  const handleMouseMove = useCallback((e) => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    
    const x = (e.clientX - rect.left) * scaleX;
    const y = (e.clientY - rect.top) * scaleY;
    
    setMousePosition({ x: e.clientX, y: e.clientY });
    
    const vehicle = getVehicleAtPosition(x, y);
    setHoveredVehicle(vehicle);
    
    // Change cursor style
    canvas.style.cursor = vehicle ? 'pointer' : 'default';
  }, [getVehicleAtPosition]);

  // Handle mouse leave
  const handleMouseLeave = useCallback(() => {
    setHoveredVehicle(null);
    const canvas = canvasRef.current;
    if (canvas) {
      canvas.style.cursor = 'default';
    }
  }, []);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) {
      console.log('⚠️ Canvas not ready');
      return;
    }

    // Add event listeners
    canvas.addEventListener('mousemove', handleMouseMove);
    canvas.addEventListener('mouseleave', handleMouseLeave);

    let animationId;
    const animate = () => {
      drawScene(safeVehicles, safeInfrastructure, hoveredVehicle);
      animationId = requestAnimationFrame(animate);
    };

    animate();
    
    return () => {
      canvas.removeEventListener('mousemove', handleMouseMove);
      canvas.removeEventListener('mouseleave', handleMouseLeave);
      if (animationId) {
        cancelAnimationFrame(animationId);
      }
    };
  }, [safeVehicles, safeInfrastructure, drawScene, hoveredVehicle, handleMouseMove, handleMouseLeave]);

  return (
    <div className="simulation-canvas-container" style={{ position: 'relative' }}>
      <canvas
        ref={canvasRef}
        width={1000}
        height={800}
        className="simulation-canvas"
      />
      {hoveredVehicle && (
        <div
          className="vehicle-tooltip"
          style={{
            position: 'fixed',
            left: `${Math.min(mousePosition.x + 15, window.innerWidth - 250)}px`,
            top: `${Math.max(mousePosition.y - 10, 10)}px`,
            zIndex: 1000,
            pointerEvents: 'none',
            transform: mousePosition.x > window.innerWidth - 250 ? 'translateX(-100%)' : 'none'
          }}
        >
          <div className="tooltip-content">
            <div className="tooltip-header">
              <strong>{hoveredVehicle.id}</strong>
              {hoveredVehicle.is_malicious && (
                <span className="tooltip-badge malicious">⚠ Under Attack</span>
              )}
            </div>
            <div className="tooltip-body">
              <div className="tooltip-row">
                <span className="tooltip-label">Position:</span>
                <span>({hoveredVehicle.x?.toFixed(1)}, {hoveredVehicle.y?.toFixed(1)})</span>
              </div>
              <div className="tooltip-row">
                <span className="tooltip-label">Speed:</span>
                <span>{hoveredVehicle.speed?.toFixed(1)} km/h</span>
              </div>
              <div className="tooltip-row">
                <span className="tooltip-label">Direction:</span>
                <span>{hoveredVehicle.direction?.toFixed(1)}°</span>
              </div>
              <div className="tooltip-row">
                <span className="tooltip-label">Type:</span>
                <span>{hoveredVehicle.vehicle_type || 'car'}</span>
              </div>
              <div className="tooltip-row">
                <span className="tooltip-label">Status:</span>
                <span className={hoveredVehicle.is_malicious ? 'status-malicious' : 'status-normal'}>
                  {hoveredVehicle.is_malicious ? 'Under Attack' : 'Normal'}
                </span>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default SimulationCanvas;

