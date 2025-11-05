import React from 'react';
import { SimulationProvider } from './context/SimulationContext';
import Dashboard from './components/Dashboard';

function App() {
  return (
    <SimulationProvider>
      <Dashboard />
    </SimulationProvider>
  );
}

export default App;

