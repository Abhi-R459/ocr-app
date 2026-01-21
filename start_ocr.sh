#!/usr/bin/env bash

set -e

APP_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$APP_DIR/.venv"
PORT=8501
URL="http://localhost:$PORT"

echo "-----------------------------------------"
echo " Local OCR App – Auto Launcher"
echo "-----------------------------------------"

# 1. Check Python
if ! command -v python3 >/dev/null 2>&1; then
    echo "Python3 not found. Please install Python."
    exit 1
fi

# 2. Create virtual environment if missing
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
fi

# 3. Activate venv
source "$VENV_DIR/bin/activate"

# 4. Upgrade pip
pip install --quiet --upgrade pip

# 5. Install dependencies
echo "Installing dependencies (first run may take time)..."
pip install --quiet -r "$APP_DIR/requirements.txt"

# 6. Open browser (Windows host from WSL)
if grep -qi microsoft /proc/version; then
    cmd.exe /c start "$URL" >/dev/null 2>&1
else
    xdg-open "$URL" >/dev/null 2>&1
fi

# 7. Start Streamlit
echo "Starting OCR App..."
streamlit run "$APP_DIR/app.py" --server.port $PORT --server.headless true
