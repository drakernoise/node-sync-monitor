#!/bin/bash
# Quick start script for Linux/macOS

echo "🚀 Blockchain Node Sync Monitor - Quick Start"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

echo "✓ Python 3 found"

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "Usage examples:"
echo "  # Single check (Hive Engine)"
echo "  python3 node_monitor.py"
echo ""
echo "  # Continuous monitoring"
echo "  python3 node_monitor.py --continuous"
echo ""
echo "  # Spanish interface"
echo "  python3 node_monitor.py --lang es --continuous"
echo ""
echo "  # Monitor Blurt node"
echo "  python3 node_monitor.py --chain blurt --continuous"
echo ""
