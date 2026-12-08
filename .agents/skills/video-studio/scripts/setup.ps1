# One-command setup for Antigravity Video Studio on Windows
$ErrorActionPreference = "Stop"

Write-Host "=== 1. Checking Winget / FFmpeg ===" -ForegroundColor Cyan
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    if (Get-Command winget -ErrorAction SilentlyContinue) {
        winget install --id Gyan.FFmpeg -e --accept-package-agreements --accept-source-agreements
        $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
    } else {
        Write-Warning "winget not found. Install FFmpeg manually and add it to PATH."
    }
} else {
    Write-Host "FFmpeg already installed." -ForegroundColor Green
}

Write-Host "=== 2. Checking Node.js & HyperFrames CLI ===" -ForegroundColor Cyan
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    throw "Node.js (>= 22.19) is required. Install from https://nodejs.org/"
}
node -v
if (-not (Get-Command hyperframes -ErrorAction SilentlyContinue)) {
    npm install -g hyperframes
} else {
    Write-Host "HyperFrames CLI already installed: $(hyperframes --version)" -ForegroundColor Green
}

Write-Host "=== 3. Ensuring HyperFrames Headless Browser ===" -ForegroundColor Cyan
hyperframes browser ensure

Write-Host "=== 4. Installing Python Packages ===" -ForegroundColor Cyan
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python 3.10+ is required."
}
python -m pip install --upgrade faster-whisper numpy Pillow google-api-python-client yt-dlp edge-tts

Write-Host "=== 5. Verifying Full Environment ===" -ForegroundColor Cyan
ffmpeg -version | Select-Object -First 2
hyperframes doctor --json
python -c "import faster_whisper, numpy, PIL, googleapiclient, yt_dlp, edge_tts; print('Python dependencies OK')"
Write-Host "Setup complete! Open this workspace in Antigravity to start creating." -ForegroundColor Green
