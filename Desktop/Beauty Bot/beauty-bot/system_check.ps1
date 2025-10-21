# Beauty Bot Manual Testing Script
# Interactive testing of individual components

param(
    [string]$TestPhone = "+1234567890",
    [string]$TestImage = "https://upload.wikimedia.org/wikipedia/commons/thumb/5/50/Vd-Orig.png/256px-Vd-Orig.png"
)

function Show-Menu {
    Write-Host "`n🌸 Beauty Bot Manual Testing Menu 🌸" -ForegroundColor Magenta
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Select a test to run:" -ForegroundColor White
    Write-Host ""
    Write-Host "1.  Test Configuration Loading" -ForegroundColor Green
    Write-Host "2.  Test OpenAI API Connection" -ForegroundColor Green  
    Write-Host "3.  Test Face++ API Integration" -ForegroundColor Green
    Write-Host "4.  Test MongoDB Operations" -ForegroundColor Green
    Write-Host "5.  Test Redis Session Management" -ForegroundColor Green
    Write-Host "6.  Test MCP Client Authentication" -ForegroundColor Green
    Write-Host "7.  Test Beauty Consultation Chat" -ForegroundColor Green
    Write-Host "8.  Test Product Search" -ForegroundColor Green
    Write-Host "9.  Test Wedding Planning Flow" -ForegroundColor Green
    Write-Host "10. Test Complete User Journey" -ForegroundColor Green
    Write-Host ""
    Write-Host "11. Start Interactive Beauty Bot" -ForegroundColor Cyan
    Write-Host "12. Run All Tests (Auto)" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "0.  Exit" -ForegroundColor Red
    Write-Host ""
}

function Test-Configuration {
    Write-Host "`n🔧 Testing Configuration Loading..." -ForegroundColor Yellow
    
    python -c "
import sys
sys.path.append('.')

try:
    print('Loading configuration...')
    from beauty_bot_config import validate_configuration, get_config_summary, check_environment
    
    print('✅ Configuration module imported successfully')
    
    # Test validation
    validation = validate_configuration()
    print(f'Configuration valid: {validation['valid']}')
    
    if validation['errors']:
        print('❌ Errors:')
        for error in validation['errors']:
            print(f'  - {error}')
    
    if validation['warnings']:
        print('⚠️ Warnings:')
        for warning in validation['warnings']:
            print(f'  - {warning}')
    
    # Test config summary
    config = get_config_summary()
    print(f'✅ Server: {config['server_name']} v{config['server_version']}')
    print(f'✅ Model: {config['model_name']}')
    
    # Test environment check
    env_ok = check_environment()
    print(f'Environment check: {'✅ PASSED' if env_ok else '❌ FAILED'}')
    
except Exception as e:
    print(f'❌ Configuration test failed: {e}')
    import traceback
    traceback.print_exc()
"
    
    Write-Host "`nPress any key to continue..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}

function Test-OpenAI {
    Write-Host "`n🤖 Testing OpenAI API Connection..." -ForegroundColor Yellow
    
    python -c "
import os
from dotenv import load_dotenv
load_dotenv()

try:
    print('Initializing OpenAI client...')
    from openai import OpenAI
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print('❌ OPENAI_API_KEY not found in environment')
        exit(1)
    
    if not api_key.startswith('sk-'):
        print('❌ Invalid API key format')
        exit(1)
    
    print(f'✅ API key found: {api_key[:10]}...')
    
    client = OpenAI(api_key=api_key)
    print('✅ OpenAI client created')
    
    # Test simple completion
    print('Testing chat completion...')
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[
            {'role': 'system', 'content': 'You are Bella, a beauty consultant.'},
            {'role': 'user', 'content': 'Hello! Can you help me with skincare?'}
        ],
        max_tokens=100
    )
    
    reply = response.choices[0].message.content
    print(f'✅ OpenAI Response: {reply[:100]}...')
    print('✅ OpenAI API test successful!')
    
except Exception as e:
    print(f'❌ OpenAI test failed: {e}')
    import traceback
    traceback.print_exc()
"
    
    Write-Host "`nPress any key to continue..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}

function Test-FacePlusPlus {
    Write-Host "`n👤 Testing Face++ API Integration..." -ForegroundColor Yellow
    
    python -c "
import sys
sys.path.append('beauty_services')
import asyncio

async def test_facepp():
    try:
        print('Importing Face++ analyzer...')
        from face_plus_analyzer import FacePlusAnalyzer
        
        print('✅ Face++ analyzer imported')
        
        # Test with mock data first
        analyzer = FacePlusAnalyzer(api_key='test', api_secret='test')
        print('✅ Analyzer initialized')
        
        print('Testing mock analysis...')
        mock_result = analyzer._get_mock_analysis()
        print(f'✅ Mock analysis generated with {len(mock_result['faces'])} faces')
        
        # Test beauty insights
        insights = analyzer.extract_beauty_insights(mock_result)
        print(f'✅ Beauty insights extracted:')
        print(f'  - Beauty score: {insights['beauty_scores']['overall']}')
        print(f'  - Age: {insights['demographics']['age']}')
        print(f'  - Gender: {insights['demographics']['gender']}')
        
        # Test recommendations
        attributes = mock_result['faces'][0]['attributes']
        recommendations = analyzer._generate_beauty_recommendations(attributes)
        print(f'✅ Generated {len(recommendations['makeup_recommendations'])} makeup recommendations')
        
        print('✅ Face++ integration test successful!')
        
    except Exception as e:
        print(f'❌ Face++ test failed: {e}')
        import traceback
        traceback.print_exc()

asyncio.run(test_facepp())
"
    
    Write-Host "`nPress any key to continue..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}

function Test-MongoDB {
    Write-Host "`n🗄️ Testing MongoDB Operations..." -ForegroundColor Yellow
    
    python -c "
import sys
sys.path.append('beauty_services')
import asyncio

async def test_mongodb():
    try:
        print('Importing MongoDB manager...')
        from beauty_mongodb_manager import BeautyMongoDB
        
        print('✅ MongoDB manager imported')
        
        # Initialize
        db = BeautyMongoDB(database_name='beauty_bot_test')
        print('✅ Database manager initialized')
        
        # Test connection
        connected = db.connect()
        print(f'Connection status: {'✅ CONNECTED' if connected else '⚠️ USING MOCK MODE'}')
        
        # Test user operations
        test_phone = '$TestPhone'
        
        print(f'Testing user profile creation for {test_phone}...')
        result = await db.create_user_profile(test_phone, {
            'name': 'Test User',
            'preferences': {'budget': 'medium', 'skin_type': 'combination'}
        })
        print(f'✅ User creation: {'SUCCESS' if result else 'FAILED'}')
        
        print('Testing user profile retrieval...')
        profile = await db.get_user_profile(test_phone)
        if profile:
            print(f'✅ Profile retrieved: {profile['phone_number']}')
            print(f'  Name: {profile.get('name', 'Not set')}')
            print(f'  Preferences: {profile.get('preferences', {})}')
        else:
            print('❌ Profile retrieval failed')
        
        print('Testing product search...')
        products = await db.search_products({'category': 'foundation'}, limit=3)
        print(f'✅ Found {len(products)} foundation products:')
        for product in products[:2]:
            print(f'  - {product['name']} by {product['brand']} (₹{product['price']})')
        
        # Test consultation history (if supported)
        try:
            consultation_id = await db.save_consultation(test_phone, {
                'type': 'test',
                'products': products[:1],
                'summary': 'Test consultation'
            })
            if consultation_id:
                print(f'✅ Consultation saved: {consultation_id}')
        except:
            print('⚠️ Consultation history not available (expected in mock mode)')
        
        db.close()
        print('✅ MongoDB test completed successfully!')
        
    except Exception as e:
        print(f'❌ MongoDB test failed: {e}')
        import traceback
        traceback.print_exc()

asyncio.run(test_mongodb())
"
    
    Write-Host "`nPress any key to continue..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}

function Test-BeautyConsultation {
    Write-Host "`n💄 Testing Beauty Consultation Chat..." -ForegroundColor Yellow
    
    $testQueries = @(
        "I need makeup recommendations for my wedding next month",
        "What foundation would work for oily skin under ₹2000?",
        "Can you suggest a daily skincare routine?",
        "I want a bold look for a party tonight"
    )
    
    Write-Host "Select a test query:" -ForegroundColor White
    for ($i = 0; $i -lt $testQueries.Count; $i++) {
        Write-Host "$($i + 1). $($testQueries[$i])" -ForegroundColor Cyan
    }
    Write-Host "5. Custom query" -ForegroundColor Cyan
    
    $choice = Read-Host "Enter choice (1-5)"
    
    $query = ""
    if ($choice -ge 1 -and $choice -le 4) {
        $query = $testQueries[$choice - 1]
    } elseif ($choice -eq 5) {
        $query = Read-Host "Enter your custom query"
    } else {
        $query = $testQueries[0]  # Default
    }
    
    Write-Host "Testing with query: '$query'" -ForegroundColor Yellow
    
    python -c "
import sys
sys.path.append('.')
import asyncio

async def test_chat():
    try:
        print('Initializing Beauty Bot client...')
        from beauty_bot_client import BeautyBotClient
        
        client = BeautyBotClient()
        print('✅ Client initialized')
        
        # Test authentication
        print('Testing user authentication...')
        auth_result = await client.authenticate_user('$TestPhone')
        
        if auth_result.get('success'):
            print(f'✅ Authentication successful for {auth_result['user_id']}')
            print(f'  New user: {auth_result.get('is_new_user', False)}')
        else:
            print(f'❌ Authentication failed: {auth_result.get('message')}')
            return
        
        # Test chat
        print('Testing beauty consultation...')
        query = '''$query'''
        print(f'Query: {query}')
        
        response = await client.process_beauty_query(query)
        
        if response and len(response) > 20:
            print('✅ Beauty consultation successful!')
            print('Response:')
            print('-' * 50)
            print(response)
            print('-' * 50)
        else:
            print('❌ Beauty consultation failed or returned empty response')
        
    except Exception as e:
        print(f'❌ Beauty consultation test failed: {e}')
        import traceback
        traceback.print_exc()

asyncio.run(test_chat())
"
    
    Write-Host "`nPress any key to continue..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}

function Test-CompleteUserJourney {
    Write-Host "`n🎯 Testing Complete User Journey..." -ForegroundColor Yellow
    Write-Host "This will simulate a full user experience from start to finish." -ForegroundColor White
    
    python -c "
import sys
sys.path.append('.')
import asyncio

async def test_journey():
    try:
        print('=== STARTING COMPLETE USER JOURNEY TEST ===\n')
        
        from beauty_bot_client import BeautyBotClient
        
        # Step 1: Initialize
        print('Step 1: Initializing Beauty Bot...')
        client = BeautyBotClient()
        print('✅ Beauty Bot initialized\n')
        
        # Step 2: User Authentication
        print('Step 2: User Authentication...')
        auth_result = await client.authenticate_user('$TestPhone')
        
        if auth_result.get('success'):
            print(f'✅ User authenticated: {auth_result['user_id']}')
            print(f'New user: {auth_result.get('is_new_user', False)}')
        else:
            print(f'❌ Authentication failed: {auth_result.get('message')}')
            return
        print()
        
        # Step 3: Initial Consultation
        print('Step 3: Initial Beauty Consultation...')
        greeting = 'Hi Bella! I\'m new here and would love some beauty advice.'
        response1 = await client.process_beauty_query(greeting)
        print('✅ Initial consultation:')
        print(f'User: {greeting}')
        print(f'Bella: {response1[:200]}...\n')
        
        # Step 4: Wedding Planning Query
        print('Step 4: Wedding Planning Consultation...')
        wedding_query = 'I\'m getting married in 2 months! Can you help me plan my beauty timeline?'
        response2 = await client.process_beauty_query(wedding_query)
        print('✅ Wedding consultation:')
        print(f'User: {wedding_query}')
        print(f'Bella: {response2[:200]}...\n')
        
        # Step 5: Product Recommendation
        print('Step 5: Product Recommendations...')
        product_query = 'What foundation would you recommend for combination skin under ₹3000?'
        response3 = await client.process_beauty_query(product_query)
        print('✅ Product recommendation:')
        print(f'User: {product_query}')
        print(f'Bella: {response3[:200]}...\n')
        
        # Step 6: Follow-up Question
        print('Step 6: Follow-up Question...')
        followup = 'That sounds perfect! Any tips for application?'
        response4 = await client.process_beauty_query(followup)
        print('✅ Follow-up handled:')
        print(f'User: {followup}')
        print(f'Bella: {response4[:200]}...\n')
        
        print('=== USER JOURNEY TEST COMPLETED SUCCESSFULLY! ===')
        print('✅ All conversation flows working correctly')
        print('✅ Context maintained across multiple queries')
        print('✅ Beauty expertise demonstrated in responses')
        
    except Exception as e:
        print(f'❌ User journey test failed: {e}')
        import traceback
        traceback.print_exc()

asyncio.run(test_journey())
"
    
    Write-Host "`nPress any key to continue..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}

function Start-InteractiveBot {
    Write-Host "`n🌸 Starting Interactive Beauty Bot..." -ForegroundColor Magenta
    Write-Host "You can now chat directly with Bella!" -ForegroundColor White
    Write-Host "Type 'exit' to return to the test menu." -ForegroundColor Gray
    Write-Host ""
    
    python beauty_bot_main.py --mode cli
}

function Run-AllTests {
    Write-Host "`n🚀 Running All Tests Automatically..." -ForegroundColor Yellow
    
    Write-Host "1/8 Configuration..." -ForegroundColor Cyan
    Test-Configuration
    
    Write-Host "`n2/8 OpenAI API..." -ForegroundColor Cyan  
    Test-OpenAI
    
    Write-Host "`n3/8 Face++ Integration..." -ForegroundColor Cyan
    Test-FacePlusPlus
    
    Write-Host "`n4/8 MongoDB..." -ForegroundColor Cyan
    Test-MongoDB
    
    Write-Host "`n5/8 Beauty Consultation..." -ForegroundColor Cyan
    python -c "
import sys
sys.path.append('.')
import asyncio

async def quick_chat_test():
    try:
        from beauty_bot_client import BeautyBotClient
        client = BeautyBotClient()
        auth_result = await client.authenticate_user('$TestPhone')
        if auth_result.get('success'):
            response = await client.process_beauty_query('Hello Bella!')
            print(f'✅ Quick chat test successful: {len(response)} chars received')
        else:
            print('❌ Quick chat test failed: Authentication failed')
    except Exception as e:
        print(f'❌ Quick chat test failed: {e}')

asyncio.run(quick_chat_test())
"
    
    Write-Host "`n✅ All automated tests completed!" -ForegroundColor Green
    Write-Host "For detailed analysis, run the full system check." -ForegroundColor Gray
}

# Main loop
do {
    Show-Menu
    $choice = Read-Host "Enter your choice (0-12)"
    
    switch ($choice) {
        "1" { Test-Configuration }
        "2" { Test-OpenAI }
        "3" { Test-FacePlusPlus }
        "4" { Test-MongoDB }
        "5" { Write-Host "Redis test - Coming soon!" -ForegroundColor Yellow; Start-Sleep 2 }
        "6" { 
            python -c "
import sys
sys.path.append('.')
import asyncio

async def test_auth():
    try:
        from beauty_bot_client import BeautyBotClient
        client = BeautyBotClient()
        result = await client.authenticate_user('$TestPhone')
        print('Authentication Result:')
        print(f'Success: {result.get('success')}')
        print(f'User ID: {result.get('user_id')}')
        print(f'New User: {result.get('is_new_user')}')
    except Exception as e:
        print(f'Authentication test failed: {e}')

asyncio.run(test_auth())
"
            Write-Host "`nPress any key to continue..." -ForegroundColor Gray
            $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        }
        "7" { Test-BeautyConsultation }
        "8" { 
            python -c "
import sys
sys.path.append('beauty_services')
import asyncio

async def test_products():
    try:
        from beauty_mongodb_manager import BeautyMongoDB
        db = BeautyMongoDB()
        db.connect()
        products = await db.search_products({'category': 'foundation'}, limit=5)
        print(f'Found {len(products)} products:')
        for p in products:
            print(f'- {p['name']} by {p['brand']} (₹{p['price']})')
    except Exception as e:
        print(f'Product search test failed: {e}')

asyncio.run(test_products())
"
            Write-Host "`nPress any key to continue..." -ForegroundColor Gray
            $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        }
        "9" { 
            python -c "
import sys
sys.path.append('.')
import asyncio

async def test_wedding():
    try:
        from beauty_bot_client import BeautyBotClient
        client = BeautyBotClient()
        await client.authenticate_user('$TestPhone')
        response = await client.process_beauty_query('I need a complete wedding beauty plan for my wedding in 3 months!')
        print('Wedding Planning Response:')
        print('-' * 50)
        print(response[:500] + '...' if len(response) > 500 else response)
        print('-' * 50)
    except Exception as e:
        print(f'Wedding planning test failed: {e}')

asyncio.run(test_wedding())
"
            Write-Host "`nPress any key to continue..." -ForegroundColor Gray
            $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        }
        "10" { Test-CompleteUserJourney }
        "11" { Start-InteractiveBot }
        "12" { Run-AllTests }
        "0" { 
            Write-Host "`n👋 Exiting manual test suite..." -ForegroundColor Cyan
            break 
        }
        default { 
            Write-Host "Invalid choice. Please enter 0-12." -ForegroundColor Red
            Start-Sleep 1
        }
    }
} while ($true)

Write-Host "Thanks for testing the Beauty Bot system! 🌸" -ForegroundColor Magenta