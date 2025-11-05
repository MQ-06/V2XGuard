from fastapi import WebSocket
from typing import List, Dict, Any
import json
import asyncio
import random


class WebSocketManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        """Accept new WebSocket connection"""
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        """Remove WebSocket connection"""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
    
    async def send_personal_message(self, message: str, websocket: WebSocket):
        """Send message to specific client"""
        try:
            await websocket.send_text(message)
        except Exception as e:
            print(f"Error sending message: {e}")
            self.disconnect(websocket)
    
    async def broadcast(self, data: Dict[str, Any]):
        """Broadcast message to all connected clients"""
        message = json.dumps(data)
        disconnected = []
        
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception as e:
                print(f"Error broadcasting: {e}")
                disconnected.append(connection)
        
        # Remove disconnected clients
        for conn in disconnected:
            self.disconnect(conn)
    
    async def broadcast_vehicle_update(self, vehicle_data: Dict[str, Any]):
        """Broadcast vehicle update"""
        await self.broadcast({
            "type": "vehicle_update",
            "data": vehicle_data
        })
    
    async def broadcast_message(self, message_data: Dict[str, Any]):
        """Broadcast V2X message"""
        await self.broadcast({
            "type": "v2x_message",
            "data": message_data
        })
    
    async def broadcast_alert(self, alert_data: Dict[str, Any]):
        """Broadcast security alert"""
        await self.broadcast({
            "type": "security_alert",
            "data": alert_data
        })
    
    async def handle_message(self, websocket: WebSocket, data: str):
        """Handle incoming WebSocket message"""
        try:
            message = json.loads(data)
            msg_type = message.get("type")
            
            if msg_type == "start_attack":
                # Handle attack start request
                attack_type = message.get("attack_type")
                if attack_type:
                    # Import here to avoid circular dependency
                    from main import traffic_manager
                    result = traffic_manager.trigger_attack(attack_type)
                    # Mark a random vehicle as malicious if spoofing attack
                    if attack_type == "spoofing" and result.get("status") == "started":
                        vehicles = traffic_manager.get_all_vehicles()
                        if vehicles:
                            random.choice(vehicles).is_malicious = True
            elif msg_type == "stop_attack":
                # Handle attack stop request
                attack_type = message.get("attack_type")
                if attack_type:
                    # Import here to avoid circular dependency
                    from main import traffic_manager
                    traffic_manager.trigger_attack(attack_type)
                    # Clear malicious flags
                    for vehicle in traffic_manager.get_all_vehicles():
                        vehicle.is_malicious = False
        except Exception as e:
            print(f"Error handling message: {e}")

