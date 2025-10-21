@echo off
echo ?? Beauty Bot Testing Suite ??
echo ================================

if not exist beauty_bot_main.py (
    echo ? This doesn't appear to be a Beauty Bot project directory.
    echo Please run this from your Beauty Bot project folder.
    pause
    exit
)

echo Select testing option:
echo.
echo 1. Quick Health Check (Recommended)
echo 2. Full System Test
echo 3. Interactive Testing
echo 4. Start Beauty Bot
echo.
set /p choice="Enter choice (1-4): "

if "%choice%"=="1" (
    echo Running quick health check...
    powershell -ExecutionPolicy Bypass -File "testing\quick_diagnostic.ps1"
) else if "%choice%"=="2" (
    echo Running full system test...
    powershell -ExecutionPolicy Bypass -File "testing\system_check.ps1" -Detailed
) else if "%choice%"=="3" (
    echo Starting interactive testing...
    powershell -ExecutionPolicy Bypass -File "testing\manual_test.ps1"
) else if "%choice%"=="4" (
    echo Starting Beauty Bot...
    python beauty_bot_main.py --mode cli
) else (
    echo Invalid choice.
)

pause
