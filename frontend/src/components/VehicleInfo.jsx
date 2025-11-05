import React, { useState } from 'react';
import { useSimulation } from '../context/SimulationContext';

const VehicleInfo = () => {
  const { vehicles } = useSimulation();
  const [selectedVehicle, setSelectedVehicle] = useState(null);
  const safeVehicles = vehicles || [];

  const handleVehicleClick = (vehicleId) => {
    const vehicle = safeVehicles.find(v => v.id === vehicleId);
    setSelectedVehicle(vehicle);
  };

  return (
    <div className="vehicle-info">
      <h3>Vehicle Information</h3>
      {selectedVehicle ? (
        <div className="vehicle-details">
          <div className="detail-item">
            <label>ID:</label>
            <span>{selectedVehicle.id}</span>
          </div>
          <div className="detail-item">
            <label>Position:</label>
            <span>({selectedVehicle.x?.toFixed(1)}, {selectedVehicle.y?.toFixed(1)})</span>
          </div>
          <div className="detail-item">
            <label>Speed:</label>
            <span>{selectedVehicle.speed?.toFixed(1)} km/h</span>
          </div>
          <div className="detail-item">
            <label>Direction:</label>
            <span>{selectedVehicle.direction?.toFixed(1)}°</span>
          </div>
          <div className="detail-item">
            <label>Type:</label>
            <span>{selectedVehicle.vehicle_type}</span>
          </div>
          {selectedVehicle.is_malicious && (
            <div className="malicious-badge">Malicious Vehicle</div>
          )}
          <button onClick={() => setSelectedVehicle(null)}>Close</button>
        </div>
      ) : (
        <div className="vehicle-list">
          {safeVehicles.slice(0, 10).map(vehicle => (
            <div
              key={vehicle.id}
              className="vehicle-item"
              onClick={() => handleVehicleClick(vehicle.id)}
            >
              <span>{vehicle.id.substring(0, 8)}...</span>
              {vehicle.is_malicious && <span className="malicious-indicator">⚠</span>}
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default VehicleInfo;

