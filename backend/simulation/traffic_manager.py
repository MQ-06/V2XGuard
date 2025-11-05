from typing import List, Dict, Optional
from .vehicle import Vehicle
from .message_generator import MessageGenerator
from .infrastructure import InfrastructureManager, TrafficLight, RSU
from attacks.spoofing_attack import SpoofingAttack
from attacks.replay_attack import ReplayAttack
from attacks.mitm_attack import MitmAttack
from attacks.dos_attack import DosAttack
from detection.rule_based_detector import RuleBasedDetector
from detection.anomaly_detector import AnomalyDetector
import random
import asyncio
from datetime import datetime


class TrafficManager:
    def __init__(self):
        self.vehicles: Dict[str, Vehicle] = {}
        self.max_vehicles = 20
        self.message_generator = MessageGenerator()
        self.infrastructure = InfrastructureManager()
        self.active_attacks: Dict[str, any] = {}
        self.rule_detector = RuleBasedDetector()
        self.ml_detector = AnomalyDetector()
        self.running = False
        self.message_history: List[Dict] = []
        self.statistics = {
            "total_messages": 0,
            "total_alerts": 0,
            "active_attacks": 0
        }
        self._init_infrastructure()
    
    def _init_infrastructure(self):
        """Initialize traffic lights and RSUs"""
        # Add traffic lights at intersection (center)
        center_x, center_y = 500, 400
        self.infrastructure.add_traffic_light(TrafficLight("", center_x - 50, center_y - 50, "green"))
        self.infrastructure.add_traffic_light(TrafficLight("", center_x + 50, center_y - 50, "red"))
        self.infrastructure.add_traffic_light(TrafficLight("", center_x - 50, center_y + 50, "yellow"))
        
        # Add RSUs at intersection
        self.infrastructure.add_rsu(RSU("", center_x, center_y))
        self.infrastructure.add_rsu(RSU("", center_x + 200, center_y))
    
    def start_simulation(self):
        """Start the simulation"""
        self.running = True
        # Initialize with some vehicles
        for i in range(5):
            vehicle = self.create_random_vehicle()
            # Set a readable ID
            vehicle.id = f"V{i+1:03d}"
            self.add_vehicle(vehicle)
        print(f"Started simulation with {len(self.vehicles)} vehicles")
    
    def stop_simulation(self):
        """Stop the simulation"""
        self.running = False
        # Stop all active attacks
        for attack in self.active_attacks.values():
            attack.stop()
        self.active_attacks.clear()
    
    def add_vehicle(self, vehicle: Vehicle) -> bool:
        if len(self.vehicles) < self.max_vehicles:
            self.vehicles[vehicle.id] = vehicle
            return True
        return False
    
    def remove_vehicle(self, vehicle_id: str):
        if vehicle_id in self.vehicles:
            del self.vehicles[vehicle_id]
    
    def get_vehicle(self, vehicle_id: str) -> Optional[Vehicle]:
        return self.vehicles.get(vehicle_id)
    
    def get_all_vehicles(self) -> List[Vehicle]:
        return list(self.vehicles.values())
    
    def update_all(self, dt: float):
        """Update all vehicles"""
        for vehicle in self.vehicles.values():
            vehicle.update_position(dt)
    
    def create_random_vehicle(self, malicious: bool = False) -> Vehicle:
        # Create vehicles on roads (horizontal or vertical)
        road_choices = [
            # Horizontal road (top)
            {"x": random.uniform(100, 900), "y": 300, "direction": random.choice([0, 180])},
            # Horizontal road (bottom)
            {"x": random.uniform(100, 900), "y": 500, "direction": random.choice([0, 180])},
            # Vertical road (left)
            {"x": 400, "y": random.uniform(100, 700), "direction": random.choice([90, 270])},
            # Vertical road (right)
            {"x": 600, "y": random.uniform(100, 700), "direction": random.choice([90, 270])},
        ]
        road = random.choice(road_choices)
        
        vehicle = Vehicle(
            id="",
            x=road["x"],
            y=road["y"],
            speed=random.uniform(30, 80),
            direction=road["direction"],
            is_malicious=malicious
        )
        return vehicle
    
    def get_statistics(self) -> Dict:
        """Get simulation statistics"""
        return {
            "total_vehicles": len(self.vehicles),
            "total_messages": self.statistics["total_messages"],
            "total_alerts": self.statistics["total_alerts"],
            "active_attacks": len(self.active_attacks)
        }
    
    def trigger_attack(self, attack_type: str) -> Dict:
        """Trigger an attack"""
        if attack_type in self.active_attacks:
            # Stop existing attack
            self.active_attacks[attack_type].stop()
            del self.active_attacks[attack_type]
            return {"status": "stopped", "attack_type": attack_type}
        
        # Start new attack
        if attack_type == "spoofing":
            attack = SpoofingAttack(f"spoofed_{random.randint(1000, 9999)}")
        elif attack_type == "replay":
            attack = ReplayAttack()
        elif attack_type == "mitm":
            attack = MitmAttack()
        elif attack_type == "dos":
            attack = DosAttack()
        else:
            raise ValueError(f"Unknown attack type: {attack_type}")
        
        attack.start()
        self.active_attacks[attack_type] = attack
        return {"status": "started", "attack_type": attack_type}
