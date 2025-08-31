Write-Host "Setting up Webscraper Project..."

# ---- Step 1: Create Virtual Environment ----
if (-Not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..."
    python -m venv venv
}

Write-Host "Virtual environment created."

# ---- Step 2: Upgrade pip ----
Write-Host "Upgrading pip..."
venv\Scripts\python.exe -m pip install --upgrade pip

# ---- Step 3: Install dependencies ----
if (Test-Path "requirements.txt") {
    Write-Host "Installing dependencies..."
    venv\Scripts\python.exe -m pip install -r requirements.txt
} else {
    Write-Host "requirements.txt not found!"
    exit 1
}

# ---- Step 4: Create output directory ----
if (-Not (Test-Path "sample_output")) {
    Write-Host "Creating output folder..."
    New-Item -ItemType Directory -Path "sample_output" | Out-Null
}

# ---- Step 5: Setup Environment Variables ----
if (-Not $env:X_USERNAME) {
    $X_USERNAME = Read-Host "Enter your X (Twitter) username"
    [System.Environment]::SetEnvironmentVariable("X_USERNAME", $X_USERNAME, "User")
}

if (-Not $env:X_PASSWORD) {
    $X_PASSWORD = Read-Host -AsSecureString "Enter your X (Twitter) password"
    $plainPassword = [System.Net.NetworkCredential]::new("", $X_PASSWORD).Password
    [System.Environment]::SetEnvironmentVariable("X_PASSWORD", $plainPassword, "User")
}

Write-Host ""
Write-Host "Setup complete!"
Write-Host "Next steps:"
Write-Host "   1. Close this PowerShell window."
Write-Host "   2. Open a new one."
Write-Host "   3. Run:"
Write-Host "       venv\Scripts\Activate.ps1"
Write-Host "       python main.py"
