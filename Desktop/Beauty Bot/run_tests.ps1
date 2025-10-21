# Beauty Bot Testing Interface
# Main entry point for all testing operations

param(
    [string]$TestType = "menu",
    [switch]$Quick = $false,
    [switch]$Full = $false,
    [switch]$Interactive = $false
)

function Show-MainMenu {
    Clear-Host
    Write-Host "🌸 Beauty Bot Testing Suite 🌸" -ForegroundColor Magenta
    Write-Host "================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Choose your testing option:" -ForegroundColor White
    Write-Host ""
    Write-Host "1. 🚀 Quick Health Check     (2 mins)" -ForegroundColor Green
    Write-Host "2. 🔍 Full System Check      (5 mins)" -ForegroundColor Yellow  
    Write-Host "3. 🎯 Interactive Testing    (Manual)" -ForegroundColor Cyan
    Write-Host "4. 📊 Generate Test Report   (10 mins)" -ForegroundColor Blue
    Write-Host ""
    Write-Host "5. 💬 Start Beauty Bot       (Chat)" -ForegroundColor Magenta
    Write-Host ""
    Write-Host "0. Exit" -ForegroundColor Red
    Write-Host ""
}

function Quick-Check {
    Write-Host "🚀 Running Quick Health Check..." -ForegroundColor Green
    
    if (Test-Path "testing\quick_diagnostic.ps1") {
        & "testing\quick_diagnostic.ps1"
    } else {
        Write-Host "❌ Quick diagnostic script not found!" -ForegroundColor Red
    }
}

function Full-Check {
    Write-Host "🔍 Running Full System Check..." -ForegroundColor Yellow
    
    if (Test-Path "testing\system_check.ps1") {
        & "testing\system_check.ps1" -Detailed
    } else {
        Write-Host "❌ System check script not found!" -ForegroundColor Red
    }
}

function Interactive-Testing {
    Write-Host "🎯 Starting Interactive Testing..." -ForegroundColor Cyan
    
    if (Test-Path "testing\manual_test.ps1") {
        & "testing\manual_test.ps1"
    } else {
        Write-Host "❌ Manual test script not found!" -ForegroundColor Red
    }
}

function Generate-Report {
    Write-Host "📊 Generating Comprehensive Test Report..." -ForegroundColor Blue
    
    $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
    $reportFile = "beauty_bot_test_report_$timestamp.txt"
    
    Write-Host "Report will be saved as: $reportFile" -ForegroundColor Gray
    
    # Run all tests and capture output
    "Beauty Bot Test Report - $(Get-Date)" | Out-File $reportFile
    "=" * 50 | Out-File $reportFile -Append
    "" | Out-File $reportFile -Append
    
    "QUICK DIAGNOSTIC:" | Out-File $reportFile -Append
    "-" * 20 | Out-File $reportFile -Append
    if (Test-Path "testing\quick_diagnostic.ps1") {
        & "testing\quick_diagnostic.ps1" *>&1 | Out-File $reportFile -Append
    }
    
    "" | Out-File $reportFile -Append
    "FULL SYSTEM CHECK:" | Out-File $reportFile -Append  
    "-" * 20 | Out-File $reportFile -Append
    if (Test-Path "testing\system_check.ps1") {
        & "testing\system_check.ps1" *>&1 | Out-File $reportFile -Append
    }
    
    Write-Host "✅ Test report generated: $reportFile" -ForegroundColor Green
}

function Start-BeautyBot {
    Write-Host "💬 Starting Beauty Bot..." -ForegroundColor Magenta
    
    if (Test-Path "beauty_bot_main.py") {
        python beauty_bot_main.py --mode cli
    } else {
        Write-Host "❌ beauty_bot_main.py not found!" -ForegroundColor Red
    }
}

# Handle command line parameters
if ($Quick) {
    Quick-Check
    exit
}

if ($Full) {
    Full-Check
    exit
}

if ($Interactive) {
    Interactive-Testing
    exit
}

# Show interactive menu
do {
    Show-MainMenu
    $choice = Read-Host "Enter your choice (0-5)"
    
    switch ($choice) {
        "1" { Quick-Check; Write-Host "`nPress any key to continue..."; $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown") }
        "2" { Full-Check; Write-Host "`nPress any key to continue..."; $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown") }
        "3" { Interactive-Testing }
        "4" { Generate-Report; Write-Host "`nPress any key to continue..."; $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown") }
        "5" { Start-BeautyBot }
        "0" { 
            Write-Host "`n👋 Thanks for using Beauty Bot Testing Suite!" -ForegroundColor Cyan
            break 
        }
        default { 
            Write-Host "Invalid choice. Please enter 0-5." -ForegroundColor Red
            Start-Sleep 1
        }
    }
} while ($true)
