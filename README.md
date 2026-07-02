# Automatic Smart Tourniquet

A Raspberry Pi–based embedded system that automatically regulates arterial tourniquet pressure using real-time heart-rate monitoring. The system continuously processes physiological sensor data and adaptively tightens or loosens the tourniquet to maintain effective blood flow restriction while reducing the risk of tissue damage during surgical procedures.

# Project Overview

This project explores the application of embedded systems and real-time control in biomedical devices. A heart-rate sensor provides continuous physiological feedback to a Raspberry Pi, which filters the incoming data and controls a motor-driven tourniquet through GPIO interfaces.

The system also includes an audible warning mechanism using a buzzer for status indication and safety feedback.

# Features
- Real-time heart-rate monitoring
- Adaptive tourniquet pressure control
- GPIO-based motor control
- Buzzer notifications for system feedback
- Signal filtering for reliable sensor measurements
- Closed-loop physiological feedback
- Biomedical safety-focused control logic

# Hardware
- Raspberry Pi
- Heart-rate sensor
- DC Motor
- Motor driver
- Buzzer
- Smart arterial tourniquet prototype

# Software

Developed entirely in **Python**, the software performs:

- Continuous heart-rate acquisition
- Signal filtering to reduce sensor noise
- Decision-making based on physiological measurements
- Real-time GPIO motor control
- GPIO buzzer control for alerts and status indication

# Control Logic

The system continuously:

1. Reads heart-rate sensor data.
2. Filters noisy measurements.
3. Determines whether additional tightening or loosening is required.
4. Controls the motor through Raspberry Pi GPIO.
5. Provides audible feedback through the buzzer.
6. Repeats the process in real time for adaptive pressure regulation.

# Technologies
- Python
- Raspberry Pi
- GPIO
- Embedded Systems
- Biomedical Instrumentation
- Real-Time Control
- Signal Processing
- Sensor Integration

# Future Improvements
- PID-based pressure regulation
- Pressure sensor integration
- OLED/LCD user interface
- Wireless monitoring via Bluetooth or Wi-Fi
- Data logging and visualization
- Battery-powered portable operation
- Machine learning for adaptive pressure prediction
