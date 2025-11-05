from typing import Dict, Any, List, Tuple
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from .feature_extractor import FeatureExtractor


class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_extractor = FeatureExtractor()
    
    def train(self, training_messages: List[Dict[str, Any]]):
        """Train the anomaly detection model"""
        if not training_messages:
            return
        
        # Extract features from training messages
        features = []
        message_history = []
        
        for msg in training_messages:
            msg_features = self.feature_extractor.extract_features(msg, message_history.copy())
            features.append(msg_features)
            message_history.append(msg)
        
        # Fit scaler and model
        features_array = np.array(features)
        scaled_features = self.scaler.fit_transform(features_array)
        self.model.fit(scaled_features)
        self.is_trained = True
    
    def detect(self, message: Dict[str, Any], message_history: List[Dict[str, Any]] = None) -> Tuple[bool, float]:
        """
        Detect anomaly in message
        Returns: (is_anomaly, anomaly_score)
        """
        if not self.is_trained:
            return False, 0.0
        
        features = self.feature_extractor.extract_features(message, message_history or [])
        features_array = np.array(features).reshape(1, -1)
        scaled_features = self.scaler.transform(features_array)
        
        prediction = self.model.predict(scaled_features)[0]
        score = self.model.score_samples(scaled_features)[0]
        
        # prediction: -1 for anomaly, 1 for normal
        is_anomaly = prediction == -1
        anomaly_score = -score  # Negative score indicates anomaly
        
        return is_anomaly, anomaly_score
    
    def get_detection_result(self, message: Dict[str, Any], message_history: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Get detailed detection result"""
        is_anomaly, score = self.detect(message, message_history)
        
        return {
            "is_anomaly": is_anomaly,
            "anomaly_score": float(score),
            "confidence": abs(float(score)),
            "message_id": message.get("message_id", ""),
            "detection_method": "ml_anomaly_detection"
        }

