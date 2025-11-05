from .base_attack import BaseAttack
from typing import Dict, Any
import uuid


class SpoofingAttack(BaseAttack):
    def __init__(self, spoofed_vehicle_id: str):
        super().__init__(str(uuid.uuid4()), "spoofing")
        self.spoofed_vehicle_id = spoofed_vehicle_id
        self.fake_position = {"x": 0, "y": 0}
    
    def execute(self, target_id: str = None) -> Dict[str, Any]:
        """Execute spoofing attack"""
        if not self.active:
            self.start()
        
        self.messages_sent += 1
        
        return {
            "message_id": str(uuid.uuid4()),
            "message_type": "BSM",
            "vehicle_id": self.spoofed_vehicle_id,  # Spoofed ID
            "position": self.fake_position,
            "speed": 0,
            "attack_type": "spoofing",
            "malicious": True
        }
    
    def stop(self):
        """Stop the attack"""
        self.active = False
    
    def set_fake_position(self, x: float, y: float):
        """Set fake position for spoofed messages"""
        self.fake_position = {"x": x, "y": y}

