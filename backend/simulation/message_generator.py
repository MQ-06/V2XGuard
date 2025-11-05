from typing import Dict, Any
from datetime import datetime
import uuid
import json
from .vehicle import Vehicle


class MessageGenerator:
    @staticmethod
    def generate_bsm(vehicle: Vehicle) -> Dict[str, Any]:
        """Generate Basic Safety Message (BSM)"""
        return {
            "message_id": str(uuid.uuid4()),
            "message_type": "BSM",
            "timestamp": datetime.now().isoformat(),
            "vehicle_id": vehicle.id,
            "position": {"x": vehicle.x, "y": vehicle.y},
            "speed": vehicle.speed,
            "direction": vehicle.direction,
            "vehicle_type": vehicle.vehicle_type
        }
    
    @staticmethod
    def generate_spat(traffic_light_id: str, state: str) -> Dict[str, Any]:
        """Generate Signal Phase and Timing (SPaT) message"""
        return {
            "message_id": str(uuid.uuid4()),
            "message_type": "SPaT",
            "timestamp": datetime.now().isoformat(),
            "traffic_light_id": traffic_light_id,
            "state": state
        }
    
    @staticmethod
    def generate_map(rsu_id: str, intersection_data: Dict) -> Dict[str, Any]:
        """Generate MAP message"""
        return {
            "message_id": str(uuid.uuid4()),
            "message_type": "MAP",
            "timestamp": datetime.now().isoformat(),
            "rsu_id": rsu_id,
            "map_data": intersection_data
        }
    
    @staticmethod
    def to_json(message: Dict[str, Any]) -> str:
        """Convert message to JSON string"""
        return json.dumps(message)
