from .base_attack import BaseAttack
from typing import Dict, Any, List
import uuid


class MitmAttack(BaseAttack):
    def __init__(self):
        super().__init__(str(uuid.uuid4()), "mitm")
        self.intercepted_messages: List[Dict[str, Any]] = []
        self.modified_messages: List[Dict[str, Any]] = []
    
    def intercept(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Intercept and potentially modify message"""
        self.intercepted_messages.append(message)
        
        if not self.active:
            return message
        
        # Modify message
        modified = message.copy()
        modified["position"] = {
            "x": message.get("position", {}).get("x", 0) + 10,
            "y": message.get("position", {}).get("y", 0) + 10
        }
        modified["message_id"] = str(uuid.uuid4())
        modified["attack_type"] = "mitm"
        modified["malicious"] = True
        
        self.modified_messages.append(modified)
        return modified
    
    def execute(self, target_id: str = None) -> Dict[str, Any]:
        """Execute MITM attack"""
        if not self.active:
            self.start()
        
        if not self.intercepted_messages:
            return None
        
        # Return last modified message
        if self.modified_messages:
            self.messages_sent += 1
            return self.modified_messages[-1]
        
        return None
    
    def stop(self):
        """Stop the attack"""
        self.active = False

