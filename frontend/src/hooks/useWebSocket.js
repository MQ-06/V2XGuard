import { useEffect, useState, useRef, useCallback } from 'react';

export const useWebSocket = ({ onMessage, url = 'ws://localhost:8000/ws' }) => {
  const [connected, setConnected] = useState(false);
  const wsRef = useRef(null);
  const reconnectTimeoutRef = useRef(null);
  const onMessageRef = useRef(onMessage);
  const reconnectAttemptsRef = useRef(0);
  const isIntentionallyClosingRef = useRef(false);
  const maxReconnectAttempts = 5;
  const reconnectDelay = 3000;

  // Keep the onMessage callback ref up to date
  useEffect(() => {
    onMessageRef.current = onMessage;
  }, [onMessage]);

  const connect = useCallback(() => {
    // Don't create a new connection if one already exists and is open or connecting
    const currentState = wsRef.current?.readyState;
    if (currentState === WebSocket.OPEN || currentState === WebSocket.CONNECTING) {
      return;
    }

    // Clear any pending reconnection attempts
    if (reconnectTimeoutRef.current) {
      clearTimeout(reconnectTimeoutRef.current);
      reconnectTimeoutRef.current = null;
    }

    // Close existing connection if it exists (in case it's in CLOSING state)
    if (wsRef.current && currentState !== WebSocket.CLOSED) {
      isIntentionallyClosingRef.current = true;
      wsRef.current.close();
      wsRef.current = null;
    }

    try {
      isIntentionallyClosingRef.current = false;
      const ws = new WebSocket(url);

      ws.onopen = () => {
        console.log('WebSocket connected');
        setConnected(true);
        wsRef.current = ws;
        reconnectAttemptsRef.current = 0; // Reset reconnect attempts on successful connection
      };

      ws.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data);
          console.log('📨 WebSocket message received:', data.type, data);
          if (onMessageRef.current) {
            onMessageRef.current(data);
          }
        } catch (error) {
          console.error('Error parsing WebSocket message:', error, event.data);
        }
      };

      ws.onerror = (error) => {
        // Only log errors if we're not intentionally closing
        if (!isIntentionallyClosingRef.current) {
          console.error('WebSocket error:', error);
        }
        setConnected(false);
      };

      ws.onclose = (event) => {
        // Don't log normal closes during cleanup
        if (!isIntentionallyClosingRef.current) {
          console.log('WebSocket closed', event.code, event.reason || '');
        }
        
        setConnected(false);
        wsRef.current = null;

        // Only attempt to reconnect if:
        // 1. It wasn't a manual close (code 1000)
        // 2. We're not intentionally closing
        // 3. We haven't exceeded max attempts
        // 4. There's no existing connection attempt
        if (
          !isIntentionallyClosingRef.current &&
          event.code !== 1000 &&
          reconnectAttemptsRef.current < maxReconnectAttempts &&
          !reconnectTimeoutRef.current
        ) {
          reconnectAttemptsRef.current += 1;
          reconnectTimeoutRef.current = setTimeout(() => {
            reconnectTimeoutRef.current = null;
            console.log(`Attempting to reconnect... (${reconnectAttemptsRef.current}/${maxReconnectAttempts})`);
            connect();
          }, reconnectDelay);
        } else if (reconnectAttemptsRef.current >= maxReconnectAttempts) {
          console.error('Max reconnection attempts reached. Please refresh the page.');
        }
      };

      wsRef.current = ws;
    } catch (error) {
      console.error('Failed to create WebSocket:', error);
      setConnected(false);
      
      // Retry connection after delay
      if (reconnectAttemptsRef.current < maxReconnectAttempts && !reconnectTimeoutRef.current) {
        reconnectAttemptsRef.current += 1;
        reconnectTimeoutRef.current = setTimeout(() => {
          reconnectTimeoutRef.current = null;
          connect();
        }, reconnectDelay);
      }
    }
  }, [url]);

  useEffect(() => {
    connect();

    return () => {
      // Cleanup on unmount
      isIntentionallyClosingRef.current = true;
      
      if (reconnectTimeoutRef.current) {
        clearTimeout(reconnectTimeoutRef.current);
        reconnectTimeoutRef.current = null;
      }
      
      if (wsRef.current) {
        const ws = wsRef.current;
        wsRef.current = null;
        // Close with normal closure code to prevent reconnection
        if (ws.readyState === WebSocket.OPEN || ws.readyState === WebSocket.CONNECTING) {
          ws.close(1000, 'Component unmounting');
        }
      }
    };
  }, [connect]);

  const sendMessage = useCallback((data) => {
    if (wsRef.current?.readyState === WebSocket.OPEN) {
      try {
        wsRef.current.send(JSON.stringify(data));
      } catch (error) {
        console.error('Error sending WebSocket message:', error);
      }
    } else {
      console.warn('WebSocket is not connected. Cannot send message.');
    }
  }, []);

  return { connected, sendMessage };
};
