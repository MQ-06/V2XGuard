import React from 'react';
import { useSimulation } from '../context/SimulationContext';

const AttackControls = () => {
  const { startAttack, stopAttack, activeAttacks } = useSimulation();

  const attackTypes = [
    { id: 'spoofing', name: 'Spoofing Attack', className: 'spoofing' },
    { id: 'replay', name: 'Replay Attack', className: 'replay' },
    { id: 'mitm', name: 'MITM Attack', className: 'mitm' },
    { id: 'dos', name: 'DoS Attack', className: 'dos' }
  ];

  const safeActiveAttacks = activeAttacks || [];

  return (
    <div className="attack-controls">
      <h3>⚠️ Attack Simulation Controls</h3>
      <div className="attack-buttons">
        {attackTypes.map(attack => {
          const isActive = safeActiveAttacks.includes(attack.id);
          return (
            <button
              key={attack.id}
              className={`attack-btn ${attack.className} ${isActive ? 'active' : ''}`}
              onClick={() => isActive ? stopAttack(attack.id) : startAttack(attack.id)}
            >
              {attack.name}
            </button>
          );
        })}
      </div>
    </div>
  );
};

export default AttackControls;
