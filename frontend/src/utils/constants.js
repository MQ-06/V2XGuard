export const MESSAGE_TYPES = {
  BSM: 'BSM',
  SPAT: 'SPaT',
  MAP: 'MAP'
};

export const ATTACK_TYPES = {
  SPOOFING: 'spoofing',
  REPLAY: 'replay',
  MITM: 'mitm',
  DOS: 'dos'
};

export const ALERT_SEVERITY = {
  LOW: 'low',
  MEDIUM: 'medium',
  HIGH: 'high',
  CRITICAL: 'critical'
};

export const CANVAS_CONFIG = {
  WIDTH: 1000,
  HEIGHT: 800,
  GRID_SIZE: 50
};

export const SIMULATION_CONFIG = {
  UPDATE_INTERVAL: 100, // ms
  MAX_VEHICLES: 20,
  MAX_MESSAGES: 100,
  MAX_ALERTS: 50
};

export const WEBSOCKET_URL = process.env.REACT_APP_WS_URL || 'ws://localhost:8000/ws';
export const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

