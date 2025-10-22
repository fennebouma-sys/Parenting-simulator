#!/bin/bash
# Parenting Simulator startup script

echo "Starting Parenting Simulator..."
echo ""

# Check for Python
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "Error: Python is not installed"
        exit 1
    fi
    PYTHON_CMD="python"
else
    PYTHON_CMD="python3"
fi

# Create saves directory if it doesn't exist
mkdir -p saves

# Run the game
$PYTHON_CMD game.py

echo ""
echo "Thanks for playing!"
