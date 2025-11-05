from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from simulation.traffic_manager import TrafficManager
from communication.websocket_manager import WebSocketManager
from utils.config import get_config
from utils.logger import setup_logger
import uvicorn
import asyncio
import random
import json
from datetime import datetime

try:
    logger = setup_logger(__name__)
except:
    import logging
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter('%(levelname)s - %(message)s'))
    logger.addHandler(handler)

config = get_config()
print("=" * 50)
print("V2XGuard Backend Starting...")
print("=" * 50)

# Initialize managers
traffic_manager = TrafficManager()
ws_manager = WebSocketManager()
is_paused = False  # Global pause state

# Background task for simulation updates
async def simulation_loop():
    """Background task to send simulation updates via WebSocket"""
    last_message_time = {}
    while True:
        try:
            await asyncio.sleep(0.1)  # Update every 100ms
            
            if not traffic_manager.running:
                continue
            
            # Only send updates if there are active connections
            if not ws_manager.active_connections:
                continue
            
            # Check if paused
            if is_paused:
                continue
            
            # Update vehicle positions
            traffic_manager.update_all(100)
            
            # Send vehicle updates
            vehicles = traffic_manager.get_all_vehicles()
            if vehicles:
                vehicles_data = {
                    "vehicles": [v.to_dict() for v in vehicles]
                }
                await ws_manager.broadcast_vehicle_update(vehicles_data)
            
            # Send infrastructure updates
            infrastructure_data = {
                "traffic_lights": [
                    {"id": tl.id, "x": tl.x, "y": tl.y, "state": tl.state}
                    for tl in traffic_manager.infrastructure.traffic_lights
                ],
                "rsus": [
                    {"id": rsu.id, "x": rsu.x, "y": rsu.y}
                    for rsu in traffic_manager.infrastructure.rsus
                ]
            }
            await ws_manager.broadcast({
                "type": "infrastructure_update",
                "data": infrastructure_data
            })
            
            # Generate and send V2X messages periodically
            current_time = datetime.now()
            for vehicle in traffic_manager.get_all_vehicles():
                vehicle_id = vehicle.id
                # Send message every 2 seconds per vehicle
                if vehicle_id not in last_message_time:
                    last_message_time[vehicle_id] = current_time
                
                time_diff = (current_time - last_message_time[vehicle_id]).total_seconds()
                if time_diff >= 2.0:
                    
                    # Check if vehicle is under attack
                    is_malicious = vehicle.is_malicious
                    
                    # If attacks are active, some messages from malicious vehicles trigger alerts
                    if traffic_manager.active_attacks and is_malicious:
                        # Generate alert with probability when attacks are active
                        if random.random() < 0.7:  # 70% chance to generate alert
                            alert = {
                                "message_id": message['message_id'],
                                "detection_method": "Rule-based Detection",
                                "severity": "high",
                                "is_anomaly": True,
                                "confidence": 0.95,
                                "timestamp": current_time.isoformat(),
                                "vehicle_id": vehicle.id,
                                "attack_type": list(traffic_manager.active_attacks.keys())[0] if traffic_manager.active_attacks else "Unknown"
                            }
                            traffic_manager.statistics["total_alerts"] += 1
                            await ws_manager.broadcast_alert(alert)
                    
                    message = traffic_manager.message_generator.generate_bsm(vehicle)
                    message['malicious'] = is_malicious
                    message['timestamp'] = current_time.isoformat()
                    if traffic_manager.active_attacks and is_malicious:
                        message['attack_type'] = list(traffic_manager.active_attacks.keys())[0]
                    
                    traffic_manager.message_history.append(message)
                    traffic_manager.statistics["total_messages"] += 1
                    
                    await ws_manager.broadcast_message(message)
                    last_message_time[vehicle_id] = current_time
                    
                    # Limit message history
                    if len(traffic_manager.message_history) > 1000:
                        traffic_manager.message_history = traffic_manager.message_history[-500:]
        
        except Exception as e:
            logger.error(f"Error in simulation loop: {e}")
            await asyncio.sleep(1)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting simulation...")
    logger.info("V2XGuard backend starting up...")
    traffic_manager.start_simulation()
    print(f"Vehicles created: {len(traffic_manager.get_all_vehicles())}")
    
    # Start background simulation loop
    simulation_task = asyncio.create_task(simulation_loop())
    print("Simulation loop started")
    print("Backend is ready! Waiting for WebSocket connections...")
    yield
    # Shutdown
    print("Shutting down...")
    logger.info("V2XGuard backend shutting down...")
    simulation_task.cancel()
    try:
        await simulation_task
    except asyncio.CancelledError:
        pass
    traffic_manager.stop_simulation()

app = FastAPI(title="V2XGuard API", lifespan=lifespan)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "V2XGuard API", "status": "running"}

@app.get("/api/vehicles")
async def get_vehicles():
    vehicles = traffic_manager.get_all_vehicles()
    return {"vehicles": [v.to_dict() for v in vehicles]}

@app.get("/api/stats")
async def get_stats():
    return traffic_manager.get_statistics()

@app.post("/api/attack/{attack_type}")
async def trigger_attack(attack_type: str):
    try:
        result = traffic_manager.trigger_attack(attack_type)
        return {"success": True, "message": f"Attack {attack_type} triggered", "result": result}
    except Exception as e:
        logger.error(f"Attack trigger failed: {e}")
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": str(e)}
        )

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await ws_manager.connect(websocket)
    print(f"✓ WebSocket connected! Total connections: {len(ws_manager.active_connections)}")
    logger.info(f"WebSocket connected. Total connections: {len(ws_manager.active_connections)}")
    try:
        # Send initial vehicle and infrastructure data immediately
        vehicles = traffic_manager.get_all_vehicles()
        print(f"✓ Sending initial data: {len(vehicles)} vehicles")
        logger.info(f"Sending initial data: {len(vehicles)} vehicles")
        
        if vehicles:
            vehicles_data = {
                "vehicles": [v.to_dict() for v in vehicles]
            }
            await ws_manager.send_personal_message(
                json.dumps({
                    "type": "vehicle_update",
                    "data": vehicles_data
                }),
                websocket
            )
            print(f"✓ Sent vehicle data: {len(vehicles_data['vehicles'])} vehicles")
        
        infrastructure_data = {
            "traffic_lights": [
                {"id": tl.id, "x": tl.x, "y": tl.y, "state": tl.state}
                for tl in traffic_manager.infrastructure.traffic_lights
            ],
            "rsus": [
                {"id": rsu.id, "x": rsu.x, "y": rsu.y}
                for rsu in traffic_manager.infrastructure.rsus
            ]
        }
        await ws_manager.send_personal_message(
            json.dumps({
                "type": "infrastructure_update",
                "data": infrastructure_data
            }),
            websocket
        )
        
        while True:
            try:
                data = await websocket.receive_text()
                message = json.loads(data)
                msg_type = message.get("type")
                
                print(f"📥 Received message: {msg_type}")
                
                # Declare global at the start
                global is_paused
                
                if msg_type == "start_attack":
                    attack_type = message.get("attack_type")
                    if attack_type:
                        print(f"🎯 Starting attack: {attack_type}")
                        result = traffic_manager.trigger_attack(attack_type)
                        # Mark random vehicle as malicious when attack starts
                        if result.get("status") == "started":
                            vehicles = traffic_manager.get_all_vehicles()
                            if vehicles:
                                vehicle = random.choice(vehicles)
                                vehicle.is_malicious = True
                                print(f"⚠️ Vehicle {vehicle.id} marked as malicious")
                        # Broadcast attack status
                        await ws_manager.broadcast({
                            "type": "attack_status",
                            "data": {
                                "attack_type": attack_type,
                                "status": result.get("status"),
                                "active_attacks": list(traffic_manager.active_attacks.keys())
                            }
                        })
                
                elif msg_type == "stop_attack":
                    attack_type = message.get("attack_type")
                    if attack_type:
                        print(f"🛑 Stopping attack: {attack_type}")
                        result = traffic_manager.trigger_attack(attack_type)
                        # Clear malicious flags when attack stops
                        if result.get("status") == "stopped":
                            for vehicle in traffic_manager.get_all_vehicles():
                                vehicle.is_malicious = False
                        # Broadcast attack status
                        await ws_manager.broadcast({
                            "type": "attack_status",
                            "data": {
                                "attack_type": attack_type,
                                "status": result.get("status"),
                                "active_attacks": list(traffic_manager.active_attacks.keys())
                            }
                        })
                
                elif msg_type == "pause_simulation":
                    is_paused = True
                    print("⏸️ Simulation paused")
                    await ws_manager.broadcast({
                        "type": "simulation_status",
                        "data": {"paused": True}
                    })
                
                elif msg_type == "resume_simulation":
                    is_paused = False
                    print("▶️ Simulation resumed")
                    await ws_manager.broadcast({
                        "type": "simulation_status",
                        "data": {"paused": False}
                    })
                    
            except json.JSONDecodeError as e:
                logger.error(f"Invalid JSON received: {e}")
            except Exception as e:
                logger.error(f"Error handling WebSocket message: {e}")
                print(f"❌ Error: {e}")
                import traceback
                traceback.print_exc()
    except WebSocketDisconnect:
        # Normal disconnection - no need to log
        pass
    except Exception as e:
        # Log unexpected errors
        logger.error(f"WebSocket error: {e}")
    finally:
        ws_manager.disconnect(websocket)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

