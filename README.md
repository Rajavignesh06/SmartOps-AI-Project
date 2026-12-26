# SmartOps AI – Intelligent IT Operations Monitoring System

## Overview

SmartOps AI is a Python-based IT infrastructure monitoring application designed to monitor computer system performance. It collects and displays important system metrics such as CPU utilization, RAM consumption, disk usage, and network activity through an interactive Streamlit dashboard.

The application helps users monitor system health, understand resource utilization, and identify potential performance issues through visual analytics and threshold-based alerts.

## Objectives

- Monitor computer system performance in real time.
- Track CPU, RAM, disk, and network utilization.
- Visualize system performance using interactive charts.
- Identify high resource consumption.
- Display warnings when resource usage exceeds predefined thresholds.
- Provide a simple interface for system performance monitoring.

## Features

- **CPU Monitoring:** Tracks processor utilization.
- **Memory Monitoring:** Displays RAM consumption.
- **Disk Monitoring:** Monitors disk space utilization.
- **Network Monitoring:** Tracks total data sent and received.
- **Interactive Dashboard:** Displays system metrics and performance graphs.
- **Performance Alerts:** Generates warnings when resource utilization crosses configured thresholds.
- **System Health Analysis:** Provides a quick overview of computer performance.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Dashboard development |
| Psutil | System performance monitoring |
| Pandas | Data processing |
| Plotly | Interactive visualization |
| Scikit-learn | Machine learning extension |
| SQLite | Database extension |

## Working Process

1. Data Collection: Psutil collects system performance metrics, including CPU, RAM, disk, and network usage.
2. Data Processing: Python processes the collected information.
3. Performance Analysis: Resource utilization is checked against predefined thresholds.
4. Visualization: Streamlit and Plotly display system metrics through an interactive dashboard.
5. Alert Generation: Warnings are displayed when resource consumption exceeds configured limits.

## Installation and Execution

### Prerequisites

- Python 3.9 or above
- Visual Studio Code
- Required Python libraries

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd SmartOps
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

### 7. Access the Dashboard

Open the following address in your browser:

```text
http://localhost:8501
```

## Applications

- IT infrastructure monitoring
- Computer performance analysis
- Server resource monitoring
- System administration
- Cloud infrastructure monitoring
- Software testing environments

## Future Enhancements

- Machine learning-based anomaly detection using Isolation Forest.
- Historical performance monitoring using SQLite.
- Multi-system and server monitoring.
- Email notifications for critical alerts.
- Resource utilization prediction.
- Automated system performance reports.
- Cloud infrastructure integration.

## Project Information

**Project Name:** SmartOps AI

**Domain:** Python, IT Infrastructure Monitoring and Artificial Intelligence

**Framework:** Streamlit

**Project Type:** Software Development Project

## Author

Developed as a project to explore Python-based system monitoring, performance analysis, and interactive dashboard development.

## License

This project is intended for educational and learning purposes.
