from abc import ABC, abstractmethod
from typing import Dict, Any
from datetime import datetime


class BaseAttack(ABC):
    def __init__(self, attack_id: str, attack_type: str):
        self.attack_id = attack_id
        self.attack_type = attack_type
        self.active = False
        self.start_time = None
        self.messages_sent = 0
    
    @abstractmethod
    def execute(self, target_id: str = None) -> Dict[str, Any]:
        """Execute the attack"""
        pass
    
    @abstractmethod
    def stop(self):
        """Stop the attack"""
        pass
    
    def start(self):
        """Start the attack"""
        self.active = True
        self.start_time = datetime.now()
    
    def get_status(self) -> Dict[str, Any]:
        """Get attack status"""
        return {
            "attack_id": self.attack_id,
            "attack_type": self.attack_type,
            "active": self.active,
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "messages_sent": self.messages_sent
        }

