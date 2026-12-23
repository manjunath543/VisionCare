@echo off
REM First-time setup for VisionCare Flutter patient app
cd /d "%~dp0"

where flutter >nul 2>nul
if errorlevel 1 (
  echo Flutter SDK not found. Install from https://docs.flutter.dev/get-started/install
  exit /b 1
)

if not exist android (
  echo Creating Android/iOS platform folders...
  flutter create . --project-name visioncare_patient --org com.visioncare
)

flutter pub get
echo.
echo Setup complete. Run: flutter run
echo For physical device: flutter run --dart-define=API_BASE_URL=http://YOUR_PC_IP:8000
