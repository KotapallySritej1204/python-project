"""
Tire Pressure & Stability Monitoring System

This module provides a comprehensive monitoring system for vehicle tire pressure
and wheel stability, including ESP (Electronic Stability Program) alerts and
tire pressure monitoring.
"""

import unittest
from typing import Dict


class TirePressureStabilityMonitor:
    """
    A comprehensive monitoring system for vehicle tire pressure and wheel stability.
    
    This class monitors tire pressures across all four wheels, tracks wheel speeds,
    and provides alerts for potential safety issues including tire pressure anomalies
    and wheel slip conditions.
    
    Attributes:
        vehicle_id (str): Unique identifier for the vehicle
        front_left_pressure (float): Front left tire pressure in PSI
        front_right_pressure (float): Front right tire pressure in PSI
        rear_left_pressure (float): Rear left tire pressure in PSI
        rear_right_pressure (float): Rear right tire pressure in PSI
        wheel_speeds (Dict[str, float]): Dictionary mapping wheel names to speeds in km/h
    """
    
    # Constants for pressure ranges and thresholds
    MIN_TIRE_PRESSURE = 20.0  # Minimum safe tire pressure in PSI
    MAX_TIRE_PRESSURE = 50.0  # Maximum safe tire pressure in PSI
    NORMAL_PRESSURE_MIN = 28.0  # Normal pressure range minimum in PSI
    NORMAL_PRESSURE_MAX = 35.0  # Normal pressure range maximum in PSI
    WHEEL_SPEED_MISMATCH_THRESHOLD = 5.0  # Speed difference threshold for slip detection in km/h
    MAX_WHEEL_SPEED = 200.0  # Maximum realistic wheel speed in km/h
    
    def __init__(self, vehicle_id: str, front_left_pressure: float = 32.0,
                 front_right_pressure: float = 32.0, rear_left_pressure: float = 32.0,
                 rear_right_pressure: float = 32.0):
        """
        Initialize the tire pressure and stability monitoring system.
        
        Args:
            vehicle_id (str): Unique identifier for the vehicle
            front_left_pressure (float): Front left tire pressure in PSI (default: 32.0)
            front_right_pressure (float): Front right tire pressure in PSI (default: 32.0)
            rear_left_pressure (float): Rear left tire pressure in PSI (default: 32.0)
            rear_right_pressure (float): Rear right tire pressure in PSI (default: 32.0)
            
        Raises:
            ValueError: If any tire pressure is negative or exceeds maximum safe pressure
        """
        self.vehicle_id = vehicle_id
        
        # Validate and set tire pressures
        self._validate_pressure(front_left_pressure)
        self._validate_pressure(front_right_pressure)
        self._validate_pressure(rear_left_pressure)
        self._validate_pressure(rear_right_pressure)
        
        self.front_left_pressure = front_left_pressure
        self.front_right_pressure = front_right_pressure
        self.rear_left_pressure = rear_left_pressure
        self.rear_right_pressure = rear_right_pressure
        
        # Initialize wheel speeds
        self.wheel_speeds = {
            "front_left": 0.0,
            "front_right": 0.0,
            "rear_left": 0.0,
            "rear_right": 0.0
        }
    
    def _validate_pressure(self, pressure: float) -> None:
        """
        Validate tire pressure values.
        
        Args:
            pressure (float): Tire pressure to validate in PSI
            
        Raises:
            ValueError: If pressure is negative or exceeds maximum safe pressure
        """
        if pressure < 0:
            raise ValueError("Tire pressure cannot be negative")
        if pressure > self.MAX_TIRE_PRESSURE:
            raise ValueError(f"Tire pressure {pressure} PSI exceeds maximum safe pressure {self.MAX_TIRE_PRESSURE} PSI")
    
    def _validate_speed(self, speed: float) -> None:
        """
        Validate wheel speed values.
        
        Args:
            speed (float): Wheel speed to validate in km/h
            
        Raises:
            ValueError: If speed is negative or exceeds maximum realistic speed
        """
        if speed < 0:
            raise ValueError("Wheel speed cannot be negative")
        if speed > self.MAX_WHEEL_SPEED:
            raise ValueError(f"Wheel speed {speed} km/h exceeds maximum realistic speed {self.MAX_WHEEL_SPEED} km/h")
    
    def update_tire_pressure(self, wheel: str, new_pressure: float) -> None:
        """
        Update tire pressure for a specific wheel.
        
        Args:
            wheel (str): Wheel identifier ('front_left', 'front_right', 'rear_left', 'rear_right')
            new_pressure (float): New tire pressure in PSI
            
        Raises:
            ValueError: If wheel identifier is invalid or pressure is invalid
        """
        valid_wheels = ["front_left", "front_right", "rear_left", "rear_right"]
        if wheel not in valid_wheels:
            raise ValueError(f"Invalid wheel identifier. Must be one of: {valid_wheels}")
        
        self._validate_pressure(new_pressure)
        
        if wheel == "front_left":
            self.front_left_pressure = new_pressure
        elif wheel == "front_right":
            self.front_right_pressure = new_pressure
        elif wheel == "rear_left":
            self.rear_left_pressure = new_pressure
        elif wheel == "rear_right":
            self.rear_right_pressure = new_pressure
    
    def update_wheel_speed(self, wheel: str, new_speed: float) -> None:
        """
        Update wheel speed for a specific wheel.
        
        Args:
            wheel (str): Wheel identifier ('front_left', 'front_right', 'rear_left', 'rear_right')
            new_speed (float): New wheel speed in km/h
            
        Raises:
            ValueError: If wheel identifier is invalid or speed is invalid
        """
        valid_wheels = ["front_left", "front_right", "rear_left", "rear_right"]
        if wheel not in valid_wheels:
            raise ValueError(f"Invalid wheel identifier. Must be one of: {valid_wheels}")
        
        self._validate_speed(new_speed)
        self.wheel_speeds[wheel] = new_speed
    
    def check_esp_alert(self) -> Dict[str, bool]:
        """
        Detect wheel speed mismatches that could indicate slip conditions.
        
        Returns:
            Dict[str, bool]: Dictionary with wheel pairs and their slip status
        """
        alerts = {}
        
        # Check front axle
        front_diff = abs(self.wheel_speeds["front_left"] - self.wheel_speeds["front_right"])
        alerts["front_axle"] = front_diff > self.WHEEL_SPEED_MISMATCH_THRESHOLD
        
        # Check rear axle
        rear_diff = abs(self.wheel_speeds["rear_left"] - self.wheel_speeds["rear_right"])
        alerts["rear_axle"] = rear_diff > self.WHEEL_SPEED_MISMATCH_THRESHOLD
        
        # Check left side
        left_diff = abs(self.wheel_speeds["front_left"] - self.wheel_speeds["rear_left"])
        alerts["left_side"] = left_diff > self.WHEEL_SPEED_MISMATCH_THRESHOLD
        
        # Check right side
        right_diff = abs(self.wheel_speeds["front_right"] - self.wheel_speeds["rear_right"])
        alerts["right_side"] = right_diff > self.WHEEL_SPEED_MISMATCH_THRESHOLD
        
        return alerts
    
    def check_tire_pressure_alert(self) -> Dict[str, Dict[str, bool]]:
        """
        Check for over/under pressure conditions for all tires.
        
        Returns:
            Dict[str, Dict[str, bool]]: Dictionary with wheel names and their pressure alert status
        """
        alerts = {}
        
        tire_pressures = {
            "front_left": self.front_left_pressure,
            "front_right": self.front_right_pressure,
            "rear_left": self.rear_left_pressure,
            "rear_right": self.rear_right_pressure
        }
        
        for wheel, pressure in tire_pressures.items():
            alerts[wheel] = {
                "under_pressure": pressure < self.MIN_TIRE_PRESSURE,
                "over_pressure": pressure > self.MAX_TIRE_PRESSURE,
                "low_pressure": pressure < self.NORMAL_PRESSURE_MIN,
                "high_pressure": pressure > self.NORMAL_PRESSURE_MAX
            }
        
        return alerts
    
    def display_status(self) -> str:
        """
        Display comprehensive status of all readings and active alerts.
        
        Returns:
            str: Formatted string containing all system status information
        """
        status_lines = []
        status_lines.append("=" * 60)
        status_lines.append(f"Tire Pressure & Stability Monitoring System")
        status_lines.append(f"Vehicle ID: {self.vehicle_id}")
        status_lines.append("=" * 60)
        
        # Tire Pressure Status
        status_lines.append("\nTIRE PRESSURE STATUS:")
        status_lines.append(f"Front Left:  {self.front_left_pressure:6.1f} PSI")
        status_lines.append(f"Front Right: {self.front_right_pressure:6.1f} PSI")
        status_lines.append(f"Rear Left:   {self.rear_left_pressure:6.1f} PSI")
        status_lines.append(f"Rear Right:  {self.rear_right_pressure:6.1f} PSI")
        
        # Wheel Speed Status
        status_lines.append("\nWHEEL SPEED STATUS:")
        for wheel, speed in self.wheel_speeds.items():
            status_lines.append(f"{wheel.replace('_', ' ').title()}: {speed:6.1f} km/h")
        
        # ESP Alerts
        esp_alerts = self.check_esp_alert()
        status_lines.append("\nESP STABILITY ALERTS:")
        for axle, alert in esp_alerts.items():
            status = "⚠️  SLIP DETECTED" if alert else "✅ Normal"
            status_lines.append(f"{axle.replace('_', ' ').title()}: {status}")
        
        # Tire Pressure Alerts
        pressure_alerts = self.check_tire_pressure_alert()
        status_lines.append("\nTIRE PRESSURE ALERTS:")
        for wheel, alerts in pressure_alerts.items():
            wheel_name = wheel.replace('_', ' ').title()
            if any(alerts.values()):
                alert_messages = []
                if alerts["under_pressure"]:
                    alert_messages.append("CRITICAL LOW")
                elif alerts["low_pressure"]:
                    alert_messages.append("Low")
                if alerts["over_pressure"]:
                    alert_messages.append("CRITICAL HIGH")
                elif alerts["high_pressure"]:
                    alert_messages.append("High")
                status_lines.append(f"{wheel_name}: ⚠️  {' & '.join(alert_messages)} Pressure")
            else:
                status_lines.append(f"{wheel_name}: ✅ Normal Pressure")
        
        status_lines.append("\n" + "=" * 60)
        return "\n".join(status_lines)


# Unit Tests
class TestTirePressureStabilityMonitor(unittest.TestCase):
    """Test cases for the TirePressureStabilityMonitor class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.monitor = TirePressureStabilityMonitor("TEST001")
    
    def test_initialization(self):
        """Test proper initialization of the monitor."""
        self.assertEqual(self.monitor.vehicle_id, "TEST001")
        self.assertEqual(self.monitor.front_left_pressure, 32.0)
        self.assertEqual(self.monitor.front_right_pressure, 32.0)
        self.assertEqual(self.monitor.rear_left_pressure, 32.0)
        self.assertEqual(self.monitor.rear_right_pressure, 32.0)
        self.assertEqual(self.monitor.wheel_speeds["front_left"], 0.0)
    
    def test_negative_pressure_validation(self):
        """Test that negative tire pressure raises ValueError."""
        with self.assertRaises(ValueError):
            TirePressureStabilityMonitor("TEST002", front_left_pressure=-5.0)
    
    def test_excessive_pressure_validation(self):
        """Test that excessive tire pressure raises ValueError."""
        with self.assertRaises(ValueError):
            TirePressureStabilityMonitor("TEST003", front_left_pressure=60.0)
    
    def test_negative_speed_validation(self):
        """Test that negative wheel speed raises ValueError."""
        with self.assertRaises(ValueError):
            self.monitor.update_wheel_speed("front_left", -10.0)
    
    def test_excessive_speed_validation(self):
        """Test that excessive wheel speed raises ValueError."""
        with self.assertRaises(ValueError):
            self.monitor.update_wheel_speed("front_left", 250.0)
    
    def test_invalid_wheel_identifier(self):
        """Test that invalid wheel identifiers raise ValueError."""
        with self.assertRaises(ValueError):
            self.monitor.update_tire_pressure("invalid_wheel", 30.0)
        
        with self.assertRaises(ValueError):
            self.monitor.update_wheel_speed("invalid_wheel", 50.0)
    
    def test_tire_pressure_update(self):
        """Test tire pressure update functionality."""
        self.monitor.update_tire_pressure("front_left", 28.0)
        self.assertEqual(self.monitor.front_left_pressure, 28.0)
    
    def test_wheel_speed_update(self):
        """Test wheel speed update functionality."""
        self.monitor.update_wheel_speed("front_right", 45.0)
        self.assertEqual(self.monitor.wheel_speeds["front_right"], 45.0)
    
    def test_esp_alert_detection(self):
        """Test ESP alert detection for wheel speed mismatches."""
        # Set up a speed mismatch scenario
        self.monitor.update_wheel_speed("front_left", 50.0)
        self.monitor.update_wheel_speed("front_right", 60.0)
        
        alerts = self.monitor.check_esp_alert()
        self.assertTrue(alerts["front_axle"])  # Should detect slip
        self.assertFalse(alerts["rear_axle"])  # Should be normal
    
    def test_tire_pressure_alerts(self):
        """Test tire pressure alert detection."""
        # Set up pressure anomaly scenarios
        self.monitor.update_tire_pressure("front_left", 15.0)  # Critical low
        self.monitor.update_tire_pressure("front_right", 45.0)  # High but safe
        
        alerts = self.monitor.check_tire_pressure_alert()
        
        # Check critical low pressure
        self.assertTrue(alerts["front_left"]["under_pressure"])
        self.assertTrue(alerts["front_left"]["low_pressure"])
        
        # Check high pressure
        self.assertTrue(alerts["front_right"]["high_pressure"])
        self.assertFalse(alerts["front_right"]["over_pressure"])
    
    def test_display_status_format(self):
        """Test that display_status returns a properly formatted string."""
        status = self.monitor.display_status()
        self.assertIn("Vehicle ID: TEST001", status)
        self.assertIn("TIRE PRESSURE STATUS:", status)
        self.assertIn("WHEEL SPEED STATUS:", status)
        self.assertIn("ESP STABILITY ALERTS:", status)
        self.assertIn("TIRE PRESSURE ALERTS:", status)


def user_interactive_mode():
    print("=== Tire Pressure & Stability Monitoring System ===")
    vehicle_id = input("Enter Vehicle ID: ").strip()
    monitor = TirePressureStabilityMonitor(vehicle_id)

    # Input tire pressures
    for wheel in ["front_left", "front_right", "rear_left", "rear_right"]:
        while True:
            try:
                value = float(input(f"Enter tire pressure for {wheel.replace('_', ' ').title()} (PSI): "))
                monitor.update_tire_pressure(wheel, value)
                break
            except ValueError as e:
                print(f"Invalid input: {e}")

    # Input wheel speeds
    for wheel in ["front_left", "front_right", "rear_left", "rear_right"]:
        while True:
            try:
                value = float(input(f"Enter wheel speed for {wheel.replace('_', ' ').title()} (km/h): "))
                monitor.update_wheel_speed(wheel, value)
                break
            except ValueError as e:
                print(f"Invalid input: {e}")

    print("\nSystem Status:")
    print(monitor.display_status())


if __name__ == "__main__":
    print("Tire Pressure & Stability Monitoring System Demo")
    print("-" * 50)
    user_interactive_mode()
    # Run unit tests
    print("\nRunning unit tests...")
    unittest.main(argv=[''], exit=False, verbosity=2)
