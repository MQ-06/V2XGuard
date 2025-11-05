from typing import Dict, Any, List
from datetime import datetime, timedelta


class RuleBasedDetector:
    def __init__(self):
        self.message_history: Dict[str, List[Dict[str, Any]]] = {}
        self.max_history = 100
    
    def detect(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Apply rule-based detection checks"""
        violations = []
        confidence = 0.0
        
        vehicle_id = message.get("vehicle_id", "")
        
        # Check 1: Speed anomalies
        speed = message.get("speed", 0)
        if speed > 200:  # Unrealistic speed
            violations.append("unrealistic_speed")
            confidence += 0.3
        
        # Check 2: Position anomalies
        pos = message.get("position", {})
        x, y = pos.get("x", 0), pos.get("y", 0)
        if abs(x) > 10000 or abs(y) > 10000:  # Out of bounds
            violations.append("invalid_position")
            confidence += 0.3
        
        # Check 3: Message frequency (replay/spoofing)
        if vehicle_id in self.message_history:
            recent_messages = self.message_history[vehicle_id]
            if len(recent_messages) > 0:
                last_msg = recent_messages[-1]
                last_time = datetime.fromisoformat(last_msg.get("timestamp", "").replace('Z', '+00:00'))
                current_time = datetime.fromisoformat(message.get("timestamp", "").replace('Z', '+00:00'))
                
                time_diff = (current_time - last_time).total_seconds()
                if time_diff < 0.01:  # Too frequent
                    violations.append("high_frequency")
                    confidence += 0.2
                
                # Check for duplicate messages
                if message.get("message_id") == last_msg.get("message_id"):
                    violations.append("duplicate_message")
                    confidence += 0.3
        
        # Check 4: Missing required fields
        required_fields = ["message_id", "timestamp", "vehicle_id"]
        missing_fields = [field for field in required_fields if not message.get(field)]
        if missing_fields:
            violations.append("missing_fields")
            confidence += 0.2
        
        # Check 5: Signature validation (if present)
        if "signature" not in message and "certificate_id" not in message:
            violations.append("missing_authentication")
            confidence += 0.1
        
        # Update history
        if vehicle_id not in self.message_history:
            self.message_history[vehicle_id] = []
        self.message_history[vehicle_id].append(message)
        
        # Keep only recent messages
        if len(self.message_history[vehicle_id]) > self.max_history:
            self.message_history[vehicle_id] = self.message_history[vehicle_id][-self.max_history:]
        
        is_anomaly = len(violations) > 0
        confidence = min(confidence, 1.0)
        
        return {
            "is_anomaly": is_anomaly,
            "violations": violations,
            "confidence": confidence,
            "message_id": message.get("message_id", ""),
            "detection_method": "rule_based"
        }

