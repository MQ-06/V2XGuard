from dataclasses import dataclass
from typing import Optional
import time
import uuid


@dataclass
class Vehicle:
    id: str
    x: float
    y: float
    speed: float
    direction: float
    vehicle_type: str = "car"
    is_malicious: bool = False
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
    
    def update_position(self, dt: float):
        """Update vehicle position based on speed and direction"""
        import math
        # Convert direction from degrees to radians
        radians = math.radians(self.direction)
        # Update position based on speed and direction
        self.x += self.speed * dt * 0.001 * math.cos(radians)
        self.y += self.speed * dt * 0.001 * math.sin(radians)
        
        # Keep vehicles within bounds
        if self.x < 0:
            self.x = 1000
        elif self.x > 1000:
            self.x = 0
        if self.y < 0:
            self.y = 800
        elif self.y > 800:
            self.y = 0
    
    def to_dict(self):
        return {
            "id": self.id,
            "x": self.x,
            "y": self.y,
            "speed": self.speed,
            "direction": self.direction,
            "vehicle_type": self.vehicle_type,
            "is_malicious": self.is_malicious
        }

