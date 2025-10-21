# Validation Script - Checks if testing suite is properly set up

Write-Host "🔍 Validating Beauty Bot Testing Suite..." -ForegroundColor Cyan

$requiredFiles = @(
    "run_tests.ps1",
    "test_beauty_bot.bat", 
    "testing\README.md"
)

$optionalFiles = @(
    "testing\system_check.ps1",
    "testing\quick_diagnostic.ps1",
    "testing\manual_test.ps1"
)

$allGood = $true

Write-Host "`nChecking required files:" -ForegroundColor Yellow
foreach ($file in $requiredFiles) {
    if (Test-Path $file) {
        Write-Host "  ✅ $file" -ForegroundColor Green
    } else {
        Write-Host "  ❌ $file" -ForegroundColor Red
        $allGood = $false
    }
}

Write-Host "`nChecking optional files:" -ForegroundColor Yellow
foreach ($file in $optionalFiles) {
    if (Test-Path $file) {
        Write-Host "  ✅ $file" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️  $file (Copy from artifacts)" -ForegroundColor Yellow
    }
}

Write-Host "`nChecking Beauty Bot files:" -ForegroundColor Yellow
$beautyBotFiles = @("beauty_bot_main.py", "requirements.txt", ".env")
foreach ($file in $beautyBotFiles) {
    if (Test-Path $file) {
        Write-Host "  ✅ $file" -ForegroundColor Green
    } else {
        Write-Host "  ❌ $file (Run Beauty Bot setup first)" -ForegroundColor Red
        $allGood = $false
    }
}

if ($allGood) {
    Write-Host "`n🎉 Testing Suite Setup Complete!" -ForegroundColor Green
    Write-Host "Run: .\run_tests.ps1" -ForegroundColor Cyan
} else {
    Write-Host "`n⚠️ Some files are missing. Please:" -ForegroundColor Yellow
    Write-Host "1. Copy the diagnostic scripts from the artifacts to testing/ folder" -ForegroundColor White
    Write-Host "2. Ensure Beauty Bot project is set up properly" -ForegroundColor White
}
