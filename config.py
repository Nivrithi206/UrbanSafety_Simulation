"""
System Configuration for Urban Safety Ecosystem
Academic IoT Project - Edge-Based Proactive Safety
"""
import os
from dataclasses import dataclass
from typing import Dict, List
@dataclass
class SensorThresholds:
    """Physiological and behavioral thresholds for risk assessment"""
    
    # Heart Rate Thresholds (BPM)
    HR_NORMAL_MIN: int = 60
    HR_NORMAL_MAX: int = 100
    HR_STRESS_MIN: int = 101
    HR_STRESS_MAX: int = 130
    HR_PANIC_MIN: int = 131
    HR_UNCONSCIOUS_MAX: int = 40
    
    # Motion Activity Thresholds
    FALL_ACCELERATION_THRESHOLD: float = 2.5  # G-force
    STILLNESS_DURATION_ALARM: int = 300  # seconds
    
    # GPS Deviation Thresholds
    ROUTE_DEVIATION_METERS: float = 500.0
    SPEED_ANOMALY_THRESHOLD: float = 0.3  # sudden speed change ratio
    
    # Audio Stress Indicators
    PANIC_VOICE_THRESHOLD: float = 0.7
    DISTRESS_AMBIENT_THRESHOLD: float = 0.6
@dataclass
class RiskLevels:
    """Risk scoring system for proactive safety assessment"""
    
    SAFE: int = 0
    LOW_RISK: int = 1
    MODERATE_RISK: int = 2
    HIGH_RISK: int = 3
    EMERGENCY: int = 4
    
    RISK_NAMES = {
        0: "SAFE",
        1: "LOW_RISK", 
        2: "MODERATE_RISK",
        3: "HIGH_RISK",
        4: "EMERGENCY"
    }
    
    COLORS = {
        0: "#00C851",  # Green
        1: "#FFA726",  # Light Orange
        2: "#FF8A65",  # Orange
        3: "#F4511E",  # Deep Orange
        4: "#D32F2F"   # Red
    }
class SystemConfig:
    """Main system configuration for edge-based IoT safety ecosystem"""
    
    # Simulation Parameters
    SENSOR_UPDATE_INTERVAL = 1.0  # seconds
    RISK_ASSESSMENT_INTERVAL = 2.0  # seconds
    DASHBOARD_REFRESH_RATE = 0.5  # seconds
    
    # Network Configuration
    NETWORK_TIMEOUT = 5.0  # seconds
    OFFLINE_BUFFER_SIZE = 1000  # messages
    CLOUD_SYNC_INTERVAL = 30.0  # seconds when online
    
    # AI Model Parameters
    MULTIMODAL_WEIGHT_PHYSIOLOGICAL = 0.4
    MULTIMODAL_WEIGHT_BEHAVIORAL = 0.3
    MULTIMODAL_WEIGHT_ENVIRONMENTAL = 0.3
    
    # Emergency Response
    EMERGENCY_CONTACT_LIST = [
        "emergency_services@city.gov",
        "family_contact@email.com",
        "workplace_security@company.com"
    ]
    
    # Privacy Settings
    LOCAL_DATA_RETENTION_HOURS = 24
    ENCRYPT_TRANSMISSIONS = True
    MINIMAL_CLOUD_DATA = True