# Tire Pressure & Stability Monitoring System

A comprehensive Python-based monitoring system for vehicle tire pressure and wheel stability, designed to provide real-time alerts for potential safety issues including tire pressure anomalies and wheel slip conditions.

## Features

### Core Monitoring Capabilities
- **Tire Pressure Monitoring**: Real-time monitoring of all four tires (front left, front right, rear left, rear right)
- **Wheel Speed Tracking**: Continuous monitoring of individual wheel speeds
- **ESP Alert System**: Detection of wheel speed mismatches indicating potential slip conditions
- **Pressure Alert System**: Comprehensive alerts for over/under pressure conditions

### Data Members
- `vehicle_id` (string): Unique identifier for the vehicle
- `front_left_pressure` (float, PSI): Front left tire pressure
- `front_right_pressure` (float, PSI): Front right tire pressure
- `rear_left_pressure` (float, PSI): Rear left tire pressure
- `rear_right_pressure` (float, PSI): Rear right tire pressure
- `wheel_speeds` (dict): Wheel name → speed in km/h mapping

### Key Methods
- **Constructor**: Initializes vehicle ID and tire/wheel values with validation
- **`update_tire_pressure(wheel, new_pressure)`**: Updates tire pressure with validation
- **`update_wheel_speed(wheel, new_speed)`**: Updates wheel speed with validation
- **`check_esp_alert()`**: Detects wheel speed differences beyond threshold (slip detection)
- **`check_tire_pressure_alert()`**: Checks for over/under pressure conditions
- **`display_status()`**: Shows all readings and active alerts

## Safety Thresholds & Constants

The system uses realistic and safety-focused thresholds:

- **Tire Pressure Ranges**:
  - Minimum Safe Pressure: 20.0 PSI
  - Maximum Safe Pressure: 50.0 PSI
  - Normal Range: 28.0 - 35.0 PSI

- **Wheel Speed Monitoring**:
  - Maximum Realistic Speed: 200 km/h
  - Slip Detection Threshold: 5.0 km/h difference

## Installation & Usage

### Prerequisites
- Python 3.6 or higher
- No external dependencies required

### Basic Usage

```python
from tire_monitoring_system import TirePressureStabilityMonitor

# Create a new monitoring instance
monitor = TirePressureStabilityMonitor("VEHICLE001")

# Update tire pressures
monitor.update_tire_pressure("front_left", 30.5)
monitor.update_tire_pressure("front_right", 31.0)

# Update wheel speeds
monitor.update_wheel_speed("front_left", 65.0)
monitor.update_wheel_speed("front_right", 67.0)

# Check for alerts
esp_alerts = monitor.check_esp_alert()
pressure_alerts = monitor.check_tire_pressure_alert()

# Display comprehensive status
print(monitor.display_status())
```

### Example Output

```
============================================================
Tire Pressure & Stability Monitoring System
Vehicle ID: VEHICLE001
============================================================

TIRE PRESSURE STATUS:
Front Left:    30.5 PSI
Front Right:   31.0 PSI
Rear Left:     32.0 PSI
Rear Right:    32.0 PSI

WHEEL SPEED STATUS:
Front Left:    65.0 km/h
Front Right:   67.0 km/h
Rear Left:      0.0 km/h
Rear Right:     0.0 km/h

ESP STABILITY ALERTS:
Front Axle: ⚠️  SLIP DETECTED
Rear Axle: ✅ Normal
Left Side: ✅ Normal
Right Side: ✅ Normal

TIRE PRESSURE ALERTS:
Front Left: ✅ Normal Pressure
Front Right: ✅ Normal Pressure
Rear Left: ✅ Normal Pressure
Rear Right: ✅ Normal Pressure

============================================================
```

## Testing

The project includes comprehensive unit tests covering all functionality:

### Running Tests
```bash
python tire_monitoring_system.py
```

Or run tests separately:
```bash
python -m unittest tire_monitoring_system.py -v
```

### Test Coverage
- **Initialization Tests**: Proper object creation and default values
- **Validation Tests**: Negative pressure/speed prevention
- **Boundary Tests**: Maximum pressure/speed limits
- **Functionality Tests**: Update methods and alert detection
- **Error Handling**: Invalid wheel identifiers and out-of-range values

## Safety Features

### Input Validation
- **Negative Values**: Prevents negative tire pressure and wheel speed
- **Realistic Limits**: Enforces maximum safe pressure (50 PSI) and speed (200 km/h)
- **Wheel Identification**: Validates wheel identifiers before updates

### Alert System
- **ESP Alerts**: Detects wheel speed mismatches indicating potential slip
- **Pressure Alerts**: Multiple alert levels (low, high, critical low, critical high)
- **Comprehensive Monitoring**: Covers all four wheels and multiple detection axes

## Code Quality Features

### Clean Code Principles
- **Constants**: All thresholds and limits defined as class constants
- **Method Organization**: Logical grouping of related functionality
- **Type Hints**: Full type annotation for better code clarity
- **Comprehensive Documentation**: Detailed docstrings for all methods

### Error Handling
- **Graceful Failures**: Clear error messages for invalid inputs
- **Input Validation**: Prevents system corruption from bad data
- **Exception Safety**: Proper exception handling throughout

## Project Structure

```
python project/
├── tire_monitoring_system.py    # Main system implementation
├── README.md                    # Project documentation
└── requirements.txt             # Dependencies (none required)
```

## Use Cases

### Automotive Applications
- **Fleet Management**: Monitor multiple vehicles simultaneously
- **Safety Systems**: Integration with vehicle safety systems
- **Maintenance Scheduling**: Early detection of tire issues
- **Performance Monitoring**: Track vehicle stability characteristics

### Industrial Applications
- **Heavy Machinery**: Monitor large vehicle fleets
- **Construction Equipment**: Track equipment stability
- **Agricultural Vehicles**: Monitor field operation safety

## Contributing

This project follows Python best practices:
- PEP 8 style guidelines
- Comprehensive unit testing
- Clear documentation and type hints
- Error handling and validation

## License

This project is open source and available under the MIT License.

## Support

For questions or issues, please refer to the comprehensive test suite and documentation included in the project.
