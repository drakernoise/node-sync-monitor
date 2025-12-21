# Getting Started

## Prerequisites

- **Python 3.7+** installed
- Internet connection (to check public nodes)
- A running local blockchain node (Hive Engine, Blurt, etc.)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/drakernoise/node-sync-monitor.git
   cd node-sync-monitor
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Monitor

### Basic Usage
To run a single check:
```bash
python node_monitor.py
```

### Continuous Dashboard
To run in continuous mode with a 60-second update interval:
```bash
python node_monitor.py --continuous --interval 60
```

### Spanish Interface
To run in Spanish:
```bash
python node_monitor.py --lang es --continuous
```

### Quick Start Scripts
- **Windows:** Double click `quickstart.bat`
- **Linux/Mac:** Run `./quickstart.sh`
