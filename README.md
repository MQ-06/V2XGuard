# V2XGuard Security Simulation - Project Overview

## 🎯 Basic Idea

**V2XGuard** is a **real-time security simulation platform** designed to demonstrate and test security vulnerabilities in **Vehicle-to-Everything (V2X) communication systems**.

---

## 🚗 What is V2X Communication?

V2X (Vehicle-to-Everything) is a communication technology that allows vehicles to:
- Communicate with other vehicles (V2V - Vehicle-to-Vehicle)
- Communicate with infrastructure (V2I - Vehicle-to-Infrastructure)
- Communicate with pedestrians (V2P - Vehicle-to-Pedestrian)
- Communicate with networks (V2N - Vehicle-to-Network)

**Purpose**: Improve road safety, traffic efficiency, and enable autonomous driving by sharing real-time information about position, speed, direction, and road conditions.

---

## 🛡️ Why Security Matters?

V2X systems are **critical safety systems**. If compromised, attackers could:
- Cause traffic accidents
- Create fake traffic conditions
- Manipulate vehicle behavior
- Disrupt traffic flow
- Compromise autonomous vehicle safety

---

## 💡 What This Project Does

### Core Concept
This project simulates a **V2X communication network** with vehicles moving on roads, and demonstrates:

1. **How V2X Communication Works**
   - Vehicles broadcast their position, speed, and status
   - Other vehicles receive this information
   - Infrastructure (traffic lights, RSUs) coordinates traffic

2. **Security Attacks**
   - Shows how attackers can exploit V2X vulnerabilities
   - Demonstrates 4 types of attacks:
     - **Spoofing**: Fake vehicle identity
     - **Replay**: Resend old messages
     - **MITM**: Intercept and modify messages
     - **DoS**: Flood the network with messages

3. **Security Detection**
   - Shows how to detect malicious activities
   - Uses rule-based detection
   - Uses machine learning for anomaly detection

4. **Real-time Monitoring**
   - Visual dashboard to monitor traffic
   - Security alerts when threats detected
   - Statistics tracking

---

## 🎮 How It Works

### Visual Simulation
- **Canvas**: Shows vehicles as colored rectangles moving on roads
- **Real-time Updates**: Vehicles move and communicate in real-time
- **Color Coding**: 
  - 🟢 Green = Normal vehicle
  - 🔴 Red = Vehicle under attack
  - 🟡 Yellow = Suspicious vehicle

### Attack Simulation
- User can trigger attacks via buttons
- Attack affects a random vehicle
- Vehicle turns red and sends malicious messages
- System detects the attack and generates alerts

### Detection System
- Analyzes every message for anomalies
- Checks for unrealistic speeds, positions, frequencies
- Uses machine learning to detect patterns
- Generates alerts when threats detected

---

## 🔧 Key Components

### 1. **Backend (Python/FastAPI)**
- Simulates vehicle movement
- Generates V2X messages
- Manages attack scenarios
- Runs detection algorithms
- Provides WebSocket API for real-time updates

### 2. **Frontend (React)**
- Visual dashboard
- Real-time canvas rendering
- Interactive controls
- Alert displays
- Statistics panels

### 3. **Attack Modules**
- Spoofing Attack
- Replay Attack
- MITM Attack
- DoS Attack

### 4. **Detection Modules**
- Rule-Based Detector
- Machine Learning Anomaly Detector



## 🎯 Goals

1. **Raise Awareness**: Show why V2X security is critical
2. **Demonstrate Attacks**: Visualize how attacks work
3. **Test Detection**: Evaluate detection algorithms
4. **Educational Tool**: Help understand V2X security
5. **Research Platform**: Enable security research


## 🚀 Key Features

- ✅ Real-time vehicle simulation
- ✅ V2X message generation
- ✅ Attack simulation (4 types)
- ✅ Threat detection (2 methods)
- ✅ Visual dashboard
- ✅ Security alerts
- ✅ Statistics tracking
- ✅ Interactive controls




## 📚 Technical Stack

- **Backend**: Python, FastAPI, WebSocket
- **Frontend**: React, Canvas API
- **ML**: scikit-learn (Isolation Forest)
- **Visualization**: HTML5 Canvas
- **Communication**: WebSocket

---

## 🎯 Summary

**V2XGuard** is a **security simulation platform** that:
1. Simulates V2X communication between vehicles
2. Demonstrates security attacks
3. Shows detection and prevention methods
4. Provides real-time visualization and monitoring

It's an **educational and research tool** for understanding V2X security vulnerabilities and countermeasures.

