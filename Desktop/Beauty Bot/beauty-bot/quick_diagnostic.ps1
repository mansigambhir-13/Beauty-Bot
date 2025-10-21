# Quick Beauty Bot Diagnostic Script
# Rapid health check for immediate issues

Write-Host "🔍 Beauty Bot Quick Diagnostic" -ForegroundColor Cyan
Write-Host "==============================" -ForegroundColor Gray

$issues = @()
$warnings = @()

# Check 1: Project structure
Write-Host "📁 Checking project structure..." -ForegroundColor Yellow

$criticalFiles = @(
    "beauty_bot_main.py",
    "beauty_bot_config.py", 
    "requirements.txt",
    ".env"
)

foreach ($file in $criticalFiles) {
    if (-not (Test-Path $file)) {
        $issues += "Missing file: $file"
    }
}

if (Test-Path "beauty_services") {
    Write-Host "   ✅ beauty_services directory found" -ForegroundColor Green
} else {
    $issues += "Missing beauty_services directory"
}

# Check 2: Python environment
Write-Host "🐍 Checking Python environment..." -ForegroundColor Yellow

try {
    $pythonVersion = python --version 2>&1
    if ($pythonVersion -match "Python (\d+)\.(\d+)") {
        $major = [int]$matches[1]
        $minor = [int]$matches[2]
        
        if ($major -ge 3 -and $minor -ge 9) {
            Write-Host "   ✅ Python version OK: $pythonVersion" -ForegroundColor Green
        } else {
            $issues += "Python version too old: $pythonVersion (need 3.9+)"
        }
    }
} catch {
    $issues += "Python not found in PATH"
}

# Check 3: Virtual environment
Write-Host "📦 Checking virtual environment..." -ForegroundColor Yellow

if (Test-Path "beauty_bot_env") {
    Write-Host "   ✅ Virtual environment found" -ForegroundColor Green
    
    # Check if it's activated
    if ($env:VIRTUAL_ENV -like "*beauty_bot_env*") {
        Write-Host "   ✅ Virtual environment is active" -ForegroundColor Green
    } else {
        $warnings += "Virtual environment not activated - run: beauty_bot_env\Scripts\activate"
    }
} else {
    $warnings += "Virtual environment not found - run: python -m venv beauty_bot_env"
}

# Check 4: Key environment variables
Write-Host "⚙️ Checking configuration..." -ForegroundColor Yellow

if (Test-Path ".env") {
    $envContent = Get-Content ".env" -Raw
    
    if ($envContent -match "OPENAI_API_KEY=sk-[\w-]+") {
        Write-Host "   ✅ OpenAI API key found" -ForegroundColor Green
    } elseif ($envContent -match "OPENAI_API_KEY=") {
        $issues += "OpenAI API key not set in .env file"
    } else {
        $issues += "OPENAI_API_KEY not found in .env file"
    }
    
    if ($envContent -match "FACEPLUS_API_KEY=\w+") {
        Write-Host "   ✅ Face++ API key found" -ForegroundColor Green
    } else {
        $warnings += "Face++ API key not configured (optional)"
    }
} else {
    $issues += ".env file not found"
}

# Check 5: Dependencies
Write-Host "📥 Checking dependencies..." -ForegroundColor Yellow

try {
    $pipPath = if (Test-Path "beauty_bot_env\Scripts\pip.exe") { 
        "beauty_bot_env\Scripts\pip.exe" 
    } else { 
        "pip" 
    }
    
    $installedPackages = & $pipPath list 2>&1 | Out-String
    
    $keyPackages = @("openai", "aiohttp", "fastapi")
    $missingPackages = @()
    
    foreach ($package in $keyPackages) {
        if ($installedPackages -notmatch $package) {
            $missingPackages += $package
        }
    }
    
    if ($missingPackages.Count -eq 0) {
        Write-Host "   ✅ Key dependencies found" -ForegroundColor Green
    } else {
        $issues += "Missing packages: $($missingPackages -join ', ')"
    }
} catch {
    $warnings += "Could not check dependencies"
}

# Check 6: Quick OpenAI test
Write-Host "🤖 Testing OpenAI connection..." -ForegroundColor Yellow

if ($issues.Count -eq 0) {
    try {
        $quickTest = python -c "
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')
if api_key and api_key.startswith('sk-'):
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model='gpt-3.5-turbo',
            messages=[{'role': 'user', 'content': 'Hi'}],
            max_tokens=1
        )
        print('OPENAI_SUCCESS')
    except Exception as e:
        print(f'OPENAI_ERROR:{e}')
else:
    print('OPENAI_NO_KEY')
" 2>&1
        
        if ($quickTest -match "OPENAI_SUCCESS") {
            Write-Host "   ✅ OpenAI API working" -ForegroundColor Green
        } elseif ($quickTest -match "OPENAI_NO_KEY") {
            # Already caught above
        } else {
            $error = if ($quickTest -match "OPENAI_ERROR:(.+)") { $matches[1] } else { "Connection failed" }
            $issues += "OpenAI API error: $error"
        }
    } catch {
        $warnings += "Could not test OpenAI API"
    }
}

# Results
Write-Host "`n📊 DIAGNOSTIC RESULTS" -ForegroundColor Cyan
Write-Host "=====================" -ForegroundColor Gray

if ($issues.Count -eq 0 -and $warnings.Count -eq 0) {
    Write-Host "🎉 ALL SYSTEMS GO!" -ForegroundColor Green
    Write-Host "Your Beauty Bot appears to be working correctly!" -ForegroundColor Green
    Write-Host ""
    Write-Host "🚀 Ready to run:" -ForegroundColor White
    Write-Host "   python beauty_bot_main.py --mode cli" -ForegroundColor Cyan
    exit 0
}

if ($issues.Count -gt 0) {
    Write-Host "❌ CRITICAL ISSUES FOUND:" -ForegroundColor Red
    foreach ($issue in $issues) {
        Write-Host "   • $issue" -ForegroundColor Red
    }
    Write-Host ""
}

if ($warnings.Count -gt 0) {
    Write-Host "⚠️ WARNINGS:" -ForegroundColor Yellow
    foreach ($warning in $warnings) {
        Write-Host "   • $warning" -ForegroundColor Yellow
    }
    Write-Host ""
}

# Quick fixes
Write-Host "🔧 QUICK FIXES:" -ForegroundColor Cyan

if ($issues -match "Missing file") {
    Write-Host "   📝 Re-run setup script to create missing files" -ForegroundColor White
}

if ($issues -match "Python not found") {
    Write-Host "   🐍 Install Python 3.9+ from https://python.org" -ForegroundColor White
}

if ($issues -match "OpenAI API key") {
    Write-Host "   🔑 Edit .env file and add: OPENAI_API_KEY=sk-your-key-here" -ForegroundColor White
}

if ($issues -match "Missing packages") {
    Write-Host "   📦 Run: pip install -r requirements.txt" -ForegroundColor White
}

if ($warnings -match "Virtual environment not activated") {
    Write-Host "   📦 Run: beauty_bot_env\Scripts\activate" -ForegroundColor White
}

Write-Host ""
Write-Host "For detailed system check, run: .\system_check.ps1" -ForegroundColor Gray

# Exit with error code if critical issues found
if ($issues.Count -gt 0) {
    exit 1
} else {
    exit 0
}