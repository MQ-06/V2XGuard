import paho.mqtt.client as mqtt
from typing import Callable, Optional
import json


class MQTTManager:
    def __init__(self, broker_host: str = "localhost", broker_port: int = 1883):
        self.broker_host = broker_host
        self.broker_port = broker_port
        self.client: Optional[mqtt.Client] = None
        self.connected = False
        self.message_callback: Optional[Callable] = None
    
    def connect(self):
        """Connect to MQTT broker"""
        self.client = mqtt.Client()
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        
        try:
            self.client.connect(self.broker_host, self.broker_port, 60)
            self.client.loop_start()
        except Exception as e:
            print(f"MQTT connection error: {e}")
    
    def _on_connect(self, client, userdata, flags, rc):
        """Callback when connected to broker"""
        if rc == 0:
            self.connected = True
            print("MQTT Connected")
            # Subscribe to V2X topics
            client.subscribe("v2x/bsm/+")
            client.subscribe("v2x/spat/+")
            client.subscribe("v2x/map/+")
        else:
            print(f"MQTT connection failed: {rc}")
    
    def _on_message(self, client, userdata, msg):
        """Callback when message received"""
        try:
            message = json.loads(msg.payload.decode())
            if self.message_callback:
                self.message_callback(message)
        except Exception as e:
            print(f"Error processing MQTT message: {e}")
    
    def publish(self, topic: str, message: dict):
        """Publish message to topic"""
        if self.client and self.connected:
            payload = json.dumps(message)
            self.client.publish(topic, payload)
    
    def set_message_callback(self, callback: Callable):
        """Set callback for received messages"""
        self.message_callback = callback
    
    def disconnect(self):
        """Disconnect from broker"""
        if self.client:
            self.client.loop_stop()
            self.client.disconnect()
            self.connected = False

