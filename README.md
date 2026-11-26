# Philips Hue – Architectural Solar Lighting Simulation

## Project Overview

A Python-based lighting simulation system developed in support of an academic architectural thesis, aiming to facilitate the creation of photorealistic visualizations of architectural scale models.

The system utilizes Philips Hue smart lighting technology to simulate the changing lighting conditions throughout a day by dynamically adjusting light intensity, color temperature and hue.

## Key Features

- Dynamic daylight cycle simulation
- Automated sunrise and sunset lighting transitions
- Independent control of five lighting groups
- Adjustable simulation speed
- Adjustable brightness scaling
- Dynamic color temperature control
- Brightness overflow protection
- Continuous simulation cycle
- Local network communication with Philips Hue Bridge

## Technologies

- Python
- Philips Hue
- Philips Hue Bridge
- Phue Python Library
- REST API
- IoT and Smart Lighting Automation

## System Architecture

![System Architecture](assets/system-architecture.svg)

## Applications

- Architectural scale model photography
- Architectural visualization
- Dynamic lighting demonstrations
- Smart lighting automation
- Experimental daylight simulation

## Project Background

This project was developed to support an academic thesis focused on the simulation of solar lighting conditions for photorealistic architectural model visualization.

## Prerequisites

- Python 3
- Philips Hue Bridge
- Compatible Philips Hue smart lights
- Local network connection between the computer and the Hue Bridge

## Installation

Clone the repository:

```bash
git clone https://github.com/FilipposKanlis/hue-solar-lighting-simulation.git
```

Navigate to the project directory:

```bash
cd hue-solar-lighting-simulation
```

Install the required Python dependency:

```bash
pip install -r requirements.txt
```

## Configuration

Open `TransitionsMaxBri.py` and replace the IP address placeholder with the local IP address of your Philips Hue Bridge:

```python
b = Bridge("ip")
```

Adjust the light IDs in the `groups` variable according to your physical lighting setup. The script also controls an independent light with ID 2.

The simulation can be customized using the following parameters:

| Parameter | Default | Description |
|---|---|---|
| `k` | 1 | Brightness multiplier |
| `speed` | 2 | Simulation speed multiplier |

## Usage

Run the simulation:

```bash
python TransitionsMaxBri.py
```

For the initial connection, press the physical link button on the Philips Hue Bridge when required for authorization.

The simulation continuously repeats the daylight cycle until manually stopped using `Ctrl+C`.

## Implementation Note

The source code preserves the original implementation developed for the academic project. Only the local IP address of the Philips Hue Bridge has been replaced with a placeholder before publication.

