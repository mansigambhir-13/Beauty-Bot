# 🧪 Beauty Bot Testing Suite

This testing suite helps you verify that your Beauty Bot system is working correctly.

## 🚀 Quick Start

### Option 1: PowerShell (Recommended)
```powershell
.\run_tests.ps1
```

### Option 2: Command Line
```powershell
# Quick check
.\run_tests.ps1 -Quick

# Full check  
.\run_tests.ps1 -Full

# Interactive testing
.\run_tests.ps1 -Interactive
```

### Option 3: Windows Batch File
Double-click: `test_beauty_bot.bat`

## 📋 Testing Options

### 🚀 Quick Health Check (2 minutes)
- Checks project structure
- Validates Python environment  
- Tests OpenAI API connection
- Verifies configuration

**When to use:** Daily development, first-time setup

### 🔍 Full System Check (5 minutes)
- Comprehensive component testing
- Database connectivity
- API integrations
- End-to-end workflow validation

**When to use:** Before deployment, troubleshooting issues

### 🎯 Interactive Testing (Manual)
- Test individual components
- Custom queries and scenarios
- Step-by-step debugging

**When to use:** Development, specific issue investigation

### 📊 Generate Test Report (10 minutes)
- Runs all tests
- Creates detailed report file
- Includes performance metrics

**When to use:** Documentation, issue reporting

## 🔧 Required Files

Make sure these testing scripts are in your `testing/` folder:

- `system_check.ps1` - Comprehensive system validation
- `quick_diagnostic.ps1` - Rapid health check  
- `manual_test.ps1` - Interactive component testing

## 📞 Troubleshooting

If tests fail:

1. **Check Prerequisites:**
   - Python 3.9+
   - Valid OpenAI API key in `.env`
   - Virtual environment activated

2. **Common Fixes:**
   ```powershell
   # Activate virtual environment
   beauty_bot_env\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Check API key
   notepad .env
   ```

3. **Get Help:**
   - Run interactive testing for detailed diagnostics
   - Generate full test report for issue reporting
   - Check the main README.md for setup instructions

## 🎯 Success Indicators

Your Beauty Bot is working when:
- ✅ Quick check shows "ALL SYSTEMS GO"
- ✅ OpenAI API responds with beauty advice
- ✅ Phone authentication works
- ✅ Beauty consultations provide product recommendations

Happy testing! 🌸✨
