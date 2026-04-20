# PX4 ROS2 ONNX Payload Drop

A modified version of the original PX4-ROS2-Hailo Payload Drop project.

## Objective
Replace the Hailo hardware-dependent inference system with ONNX Runtime using minimal code changes.

## Key Changes
- Removed Hailo dependency
- Replaced `.hef` model pipeline with `.onnx`
- Added ONNX Runtime inference
- Preserved ROS2 node structure
- Existing mission logic unchanged

## Technologies
- Ubuntu 24.04
- ROS 2 Jazzy
- PX4 SITL
- Gazebo Harmonic
- Python
- OpenCV
- ONNX Runtime

## Files
- `hades_lander/` Main package
- `launch/` Launch files
- `config/` Config files
- `best_480_int8.onnx` Model

## Build
```bash
colcon build
