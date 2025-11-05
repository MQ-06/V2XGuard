from .base_attack import BaseAttack
from typing import Dict, Any, List
import uuid
from datetime import datetime


class ReplayAttack(BaseAttack):
    def __init__(self):
        super().__init__(str(uuid.uuid4()), "replay")
        self.captured_messages: List[Dict[str, Any]] = []
        self.replay_index = 0
    
    def capture_message(self, message: Dict[str, Any]):
        """Capture a message for replay"""
        self.captured_messages.append(message)
    
    def execute(self, target_id: str = None) -> Dict[str, Any]:
        """Execute replay attack"""
        if not self.active:
            self.start()
        
        if not self.captured_messages:
            return None
        
        # Replay captured message with new timestamp
        original_message = self.captured_messages[self.replay_index % len(self.captured_messages)]
        replayed_message = original_message.copy()
        replayed_message["timestamp"] = datetime.now().isoformat()
        replayed_message["message_id"] = str(uuid.uuid4())
        replayed_message["attack_type"] = "replay"
        replayed_message["malicious"] = True
        
        self.replay_index += 1
        self.messages_sent += 1
        
        return replayed_message
    
    def stop(self):
        """Stop the attack"""
        self.active = False
        self.replay_index = 0

