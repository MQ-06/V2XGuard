from .base_attack import BaseAttack
from typing import Dict, Any
import uuid
import time


class DosAttack(BaseAttack):
    def __init__(self, flood_rate: int = 100):
        super().__init__(str(uuid.uuid4()), "dos")
        self.flood_rate = flood_rate  # Messages per second
        self.last_flood_time = time.time()
    
    def execute(self, target_id: str = None) -> Dict[str, Any]:
        """Execute DoS attack by flooding messages"""
        if not self.active:
            self.start()
        
        current_time = time.time()
        if current_time - self.last_flood_time >= (1.0 / self.flood_rate):
            self.messages_sent += 1
            self.last_flood_time = current_time
            
            return {
                "message_id": str(uuid.uuid4()),
                "message_type": "BSM",
                "vehicle_id": target_id or "dos_attacker",
                "position": {"x": 0, "y": 0},
                "speed": 0,
                "attack_type": "dos",
                "malicious": True,
                "flood_message": True
            }
        
        return None
    
    def stop(self):
        """Stop the attack"""
        self.active = False

