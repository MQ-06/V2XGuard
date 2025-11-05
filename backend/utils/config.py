import os
from typing import Dict, Any
from pathlib import Path


class Config:
    def __init__(self):
        self.config_file = Path("config.json")
        self.settings: Dict[str, Any] = {}
        self.load_defaults()
        self.load_from_file()
    
    def load_defaults(self):
        """Load default configuration"""
        self.settings = {
            "server": {
                "host": "0.0.0.0",
                "port": 8000
            },
            "simulation": {
                "max_vehicles": 20,
                "update_interval": 0.1,
                "canvas_width": 1000,
                "canvas_height": 1000
            },
            "security": {
                "enable_encryption": True,
                "enable_signatures": True,
                "certificate_expiry_days": 365
            },
            "mqtt": {
                "enabled": False,
                "broker_host": "localhost",
                "broker_port": 1883
            },
            "detection": {
                "enable_ml": True,
                "enable_rules": True,
                "anomaly_threshold": 0.7
            }
        }
    
    def load_from_file(self):
        """Load configuration from file"""
        if self.config_file.exists():
            try:
                import json
                with open(self.config_file, 'r') as f:
                    file_settings = json.load(f)
                    self.settings.update(file_settings)
            except Exception as e:
                print(f"Error loading config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        keys = key.split('.')
        value = self.settings
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any):
        """Set configuration value"""
        keys = key.split('.')
        settings = self.settings
        
        for k in keys[:-1]:
            if k not in settings:
                settings[k] = {}
            settings = settings[k]
        
        settings[keys[-1]] = value


# Global config instance
config = Config()

def get_config():
    return config

