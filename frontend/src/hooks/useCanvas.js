import { useRef, useCallback } from 'react';

export const useCanvas = (canvasRef) => {
  const drawScene = useCallback((vehicles, infrastructure, hoveredVehicle = null) => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw dark background
    ctx.fillStyle = '#0f1419';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    
    // Debug: Log vehicle count
    if (vehicles && vehicles.length > 0) {
      console.log(`🎨 Drawing ${vehicles.length} vehicles`);
    }

    // Draw road network (cross intersection)
    ctx.strokeStyle = '#2a2a3e';
    ctx.lineWidth = 60;
    
    // Horizontal road (top)
    ctx.beginPath();
    ctx.moveTo(0, canvas.height / 2 - 30);
    ctx.lineTo(canvas.width, canvas.height / 2 - 30);
    ctx.stroke();
    
    // Horizontal road (bottom)
    ctx.beginPath();
    ctx.moveTo(0, canvas.height / 2 + 30);
    ctx.lineTo(canvas.width, canvas.height / 2 + 30);
    ctx.stroke();
    
    // Vertical road
    ctx.beginPath();
    ctx.moveTo(canvas.width / 2 - 30, 0);
    ctx.lineTo(canvas.width / 2 - 30, canvas.height);
    ctx.stroke();
    
    ctx.beginPath();
    ctx.moveTo(canvas.width / 2 + 30, 0);
    ctx.lineTo(canvas.width / 2 + 30, canvas.height);
    ctx.stroke();

    // Draw road center lines (dashed yellow)
    ctx.strokeStyle = '#FFD700';
    ctx.lineWidth = 3;
    ctx.setLineDash([10, 10]);
    
    // Horizontal center line
    ctx.beginPath();
    ctx.moveTo(0, canvas.height / 2);
    ctx.lineTo(canvas.width, canvas.height / 2);
    ctx.stroke();
    
    // Vertical center line
    ctx.beginPath();
    ctx.moveTo(canvas.width / 2, 0);
    ctx.lineTo(canvas.width / 2, canvas.height);
    ctx.stroke();
    
    ctx.setLineDash([]); // Reset line dash

    // Draw vehicles with communication ranges
    if (vehicles && vehicles.length > 0) {
      vehicles.forEach(vehicle => {
        // Determine vehicle color based on status
        let vehicleColor = '#2ecc71'; // Normal (green)
        if (vehicle.is_malicious) {
          vehicleColor = '#e74c3c'; // Under Attack (red)
        } else if (vehicle.is_suspicious) {
          vehicleColor = '#f39c12'; // Suspicious (yellow)
        }

        // Draw communication range circles
        const rangeRadius = 100;
        ctx.strokeStyle = vehicleColor;
        ctx.lineWidth = 1;
        ctx.globalAlpha = 0.2;
        
        // Draw multiple concentric circles for range visualization
        for (let i = 1; i <= 3; i++) {
          ctx.beginPath();
          ctx.arc(vehicle.x, vehicle.y, rangeRadius * i / 3, 0, 2 * Math.PI);
          ctx.stroke();
        }
        
        ctx.globalAlpha = 1.0;

        // Draw vehicle as rectangle
        const vehicleWidth = 40;
        const vehicleHeight = 20;
        ctx.fillStyle = vehicleColor;
        ctx.fillRect(
          vehicle.x - vehicleWidth / 2,
          vehicle.y - vehicleHeight / 2,
          vehicleWidth,
          vehicleHeight
        );

        // Draw vehicle border - highlight if hovered
        if (hoveredVehicle && hoveredVehicle.id === vehicle.id) {
          ctx.strokeStyle = '#ffff00';
          ctx.lineWidth = 4;
        } else {
          ctx.strokeStyle = '#ffffff';
          ctx.lineWidth = 2;
        }
        ctx.strokeRect(
          vehicle.x - vehicleWidth / 2,
          vehicle.y - vehicleHeight / 2,
          vehicleWidth,
          vehicleHeight
        );

        // Draw vehicle ID label
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 12px sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        let vehicleLabel = 'V001';
        if (vehicle.id) {
          // Use first 4 characters if ID is long, otherwise use full ID
          vehicleLabel = vehicle.id.length > 4 ? vehicle.id.substring(0, 4) : vehicle.id;
        }
        ctx.fillText(vehicleLabel, vehicle.x, vehicle.y);

        // Draw direction indicator (small arrow)
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 2;
        ctx.beginPath();
        const arrowLength = 15;
        const angle = (vehicle.direction || 0) * Math.PI / 180;
        ctx.moveTo(vehicle.x, vehicle.y);
        ctx.lineTo(
          vehicle.x + Math.cos(angle) * arrowLength,
          vehicle.y + Math.sin(angle) * arrowLength
        );
        ctx.stroke();
      });
    }

    // Draw infrastructure (traffic lights and RSUs)
    if (infrastructure?.traffic_lights) {
      infrastructure.traffic_lights.forEach(tl => {
        ctx.fillStyle = tl.state === 'green' ? '#00ff00' : tl.state === 'yellow' ? '#ffff00' : '#ff0000';
        ctx.beginPath();
        ctx.arc(tl.x, tl.y, 12, 0, 2 * Math.PI);
        ctx.fill();
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 2;
        ctx.stroke();
        
        // Draw traffic light label
        ctx.fillStyle = '#ffffff';
        ctx.font = '10px sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'top';
        ctx.fillText('TL', tl.x, tl.y + 15);
      });
    }

    if (infrastructure?.rsus) {
      infrastructure.rsus.forEach(rsu => {
        ctx.fillStyle = '#4169E1';
        ctx.beginPath();
        ctx.arc(rsu.x, rsu.y, 15, 0, 2 * Math.PI);
        ctx.fill();
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 2;
        ctx.stroke();
        
        // Draw RSU label
        ctx.fillStyle = '#ffffff';
        ctx.font = '10px sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'top';
        ctx.fillText('RSU', rsu.x, rsu.y + 18);
      });
    }
  }, []);

  return { drawScene };
};
