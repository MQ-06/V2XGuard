from typing import Dict, Any, List
import numpy as np
from datetime import datetime


class FeatureExtractor:
    @staticmethod
    def extract_features(message: Dict[str, Any], message_history: List[Dict[str, Any]] = None) -> List[float]:
        """Extract features from V2X message for ML detection"""
        features = []
        
        # Basic message features
        features.append(float(message.get("speed", 0)))
        features.append(float(message.get("direction", 0)))
        
        # Position features
        pos = message.get("position", {})
        features.append(float(pos.get("x", 0)))
        features.append(float(pos.get("y", 0)))
        
        # Temporal features
        timestamp = message.get("timestamp", "")
        if timestamp:
            try:
                dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                features.append(float(dt.timestamp()))
            except:
                features.append(0.0)
        else:
            features.append(0.0)
        
        # Message type encoding
        msg_type = message.get("message_type", "BSM")
        type_features = [0.0, 0.0, 0.0]  # BSM, SPaT, MAP
        if msg_type == "BSM":
            type_features[0] = 1.0
        elif msg_type == "SPaT":
            type_features[1] = 1.0
        elif msg_type == "MAP":
            type_features[2] = 1.0
        features.extend(type_features)
        
        # Historical features
        if message_history:
            recent_messages = message_history[-10:]  # Last 10 messages
            if recent_messages:
                speeds = [m.get("speed", 0) for m in recent_messages]
                features.append(np.mean(speeds))
                features.append(np.std(speeds) if len(speeds) > 1 else 0.0)
                
                # Message frequency
                if len(recent_messages) > 1:
                    timestamps = [m.get("timestamp", "") for m in recent_messages]
                    try:
                        times = [datetime.fromisoformat(ts.replace('Z', '+00:00')).timestamp() 
                                for ts in timestamps if ts]
                        if len(times) > 1:
                            intervals = [times[i] - times[i-1] for i in range(1, len(times))]
                            features.append(np.mean(intervals))
                        else:
                            features.append(0.0)
                    except:
                        features.append(0.0)
                else:
                    features.append(0.0)
            else:
                features.extend([0.0, 0.0, 0.0])
        else:
            features.extend([0.0, 0.0, 0.0])
        
        return features
    
    @staticmethod
    def get_feature_names() -> List[str]:
        """Get names of extracted features"""
        return [
            "speed", "direction", "x", "y", "timestamp",
            "msg_type_bsm", "msg_type_spat", "msg_type_map",
            "avg_speed", "std_speed", "msg_interval"
        ]

