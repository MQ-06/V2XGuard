from dataclasses import dataclass
from typing import List, Optional
import uuid


@dataclass
class TrafficLight:
    id: str
    x: float
    y: float
    state: str = "green"  # green, yellow, red
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
    
    def toggle(self):
        states = ["green", "yellow", "red"]
        current_idx = states.index(self.state)
        self.state = states[(current_idx + 1) % len(states)]
    
    def to_dict(self):
        return {
            "id": self.id,
            "x": self.x,
            "y": self.y,
            "state": self.state
        }


@dataclass
class RSU:
    id: str
    x: float
    y: float
    range: float = 500.0
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
    
    def to_dict(self):
        return {
            "id": self.id,
            "x": self.x,
            "y": self.y,
            "range": self.range
        }


class InfrastructureManager:
    def __init__(self):
        self.traffic_lights: List[TrafficLight] = []
        self.rsus: List[RSU] = []
    
    def add_traffic_light(self, traffic_light: TrafficLight):
        self.traffic_lights.append(traffic_light)
    
    def add_rsu(self, rsu: RSU):
        self.rsus.append(rsu)
    
    def get_all(self):
        return {
            "traffic_lights": [tl.to_dict() for tl in self.traffic_lights],
            "rsus": [rsu.to_dict() for rsu in self.rsus]
        }

