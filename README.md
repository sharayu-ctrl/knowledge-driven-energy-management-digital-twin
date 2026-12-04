# Knowledge-Driven Cognitive Digital Twin for Intelligent Energy Management

A knowledge-driven cognitive digital twin designed to support intelligent energy monitoring, anomaly detection, fault diagnosis, and energy optimization in smart buildings and townships.

## Project Overview

The system combines Digital Twin technology, Machine Learning, Knowledge Graphs, Explainable AI, and Generative AI to monitor and analyze energy-consuming assets.

The primary user is the Facility / Energy Manager.

## Key Use Cases

1. Building Energy Anomaly Detection
2. Solar PV Underperformance Detection
3. Water Pump Anomaly Detection

## System Architecture

Data Sources
    ↓
Data Engineering
    ↓
Digital Twin
    ↓
Knowledge Graph
    ↓
Machine Learning and Reasoning
    ↓
Explainable AI
    ↓
Recommendations
    ↓
AI Assistant and Dashboard

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Knowledge Graph | Neo4j |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Explainable AI | SHAP |
| Frontend | HTML, CSS, JavaScript |
| 3D Visualization | Three.js, WebXR |
| Testing | Pytest |
| Deployment | Docker |

## Project Structure

```text
backend/
tests/
docs/
scripts/
```

The project structure will expand as individual modules are implemented.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/sharayu-ctrl/knowledge-driven-energy-management-digital-twin.git
cd knowledge-driven-energy-management-digital-twin
```

### 2. Create virtual environment

```bash
py -3.12 -m venv .venv
```

### 3. Activate environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m uvicorn backend.app.main:app --reload
```

## API Documentation

Once the application is running:

- Home: http://127.0.0.1:8000/
- Health: http://127.0.0.1:8000/api/v1/health
- Swagger: http://127.0.0.1:8000/docs

## Testing

Run automated tests:

```bash
python -m pytest -v
```

## Dataset Sources

The project will use documented public datasets and weather sources, including:

- Building: BDG2
- HVAC: ASHRAE RP-1043 and PLEIAData
- Solar: NREL PVDAQ and a solar image dataset
- Water Pumps: Zenodo Water Pump Dataset
- Equipment Metadata: ASHRAE RP-1801
- Weather: Open-Meteo

Dataset availability, licensing, preprocessing, and provenance will be documented separately.

## Development Status

Currently implemented:

- Initial FastAPI application
- Centralized application configuration
- Health-check API
- Central API router
- Automated API tests

Further modules are under development.

## Team

Developed as an academic group project by a four-member team.

## Disclaimer

This is an academic prototype. It does not represent a deployed system or access to private operational data from any real township.
