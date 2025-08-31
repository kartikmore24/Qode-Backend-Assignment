#!/bin/bash

echo "🚀 Setting up Webscraper Project..."

# ---- Step 1: Create Virtual Environment ----
if [ ! -d "venv" ]; then
  echo "📦 Creating virtual environment..."
  python3 -m venv venv
fi

# Activate venv
source venv/bin/activate
echo "✅ Virtual environment activated."

# ---- Step 2: Upgrade pip ----
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# ---- Step 3: Install dependencies ----
if [ -f "requirements.txt" ]; then
  echo "📥 Installing dependencies..."
  pip install -r requirements.txt
else
  echo "⚠️ requirements.txt not found!"
  exit 1
fi

# ---- Step 4: Create output directory ----
if [ ! -d "sample_output" ]; then
  echo "📂 Creating output folder..."
  mkdir sample_output
fi

# ---- Step 5: Setup Environment Variables ----
# (ask user for credentials interactively if not already set)
if [ -z "$X_USERNAME" ]; then
  read -p "Enter your X (Twitter) username: " X_USERNAME
  echo "export X_USERNAME=\"$X_USERNAME\"" >> venv/bin/activate
fi

if [ -z "$X_PASSWORD" ]; then
  read -sp "Enter your X (Twitter) password: " X_PASSWORD
  echo
  echo "export X_PASSWORD=\"$X_PASSWORD\"" >> venv/bin/activate
fi

echo "🔑 Credentials stored in virtual environment activation script."

# ---- Step 6: Done ----
echo "✅ Setup complete!"
echo "👉 To start, run: source venv/bin/activate && python main.py"
