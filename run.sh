#!/bin/bash
set -e

cd "$(dirname "$0")"

echo "Starting MicroLend Lab..."

# Create virtual environment if missing
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Generate and preserve a local application secret
if [ ! -f ".lab_secret" ]; then
    python3 -c 'import secrets; print(secrets.token_hex(32))' > .lab_secret
    chmod 600 .lab_secret
fi

export SECRET_KEY="$(cat .lab_secret)"

# Configure admin and generate sample data
python scripts/admin_setup.py
python scripts/generate_data.py

echo "MicroLend Lab is ready!"
echo "Open http://127.0.0.1:5000"

# Start local application
exec python app.py
