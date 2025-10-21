# Beauty Bot - AI-Powered Beauty Consultation System

A sophisticated beauty consultation application that combines facial analysis with AI-powered recommendations to provide personalized beauty advice and product suggestions.

## Features

### Core Functionality
- **AI-Powered Conversations**: Smart beauty consultation using OpenAI's language models
- **Facial Analysis**: Advanced face analysis using Face++ API for personalized recommendations
- **Product Database**: Curated collection of Indian beauty products with pricing
- **User Profiles**: Persistent user data and consultation history
- **Conversation Memory**: Context-aware responses that build on previous interactions

### Technical Capabilities
- **Async Architecture**: Non-blocking operations for better performance
- **Mock Mode**: Enhanced fallback system when external APIs are unavailable
- **Error Handling**: Robust error management and graceful degradation
- **Multi-stage Conversations**: Smart conversation flow with progress tracking

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/mansigambhir-13/Beauty-Bot.git
cd Beauty-Bot
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your-openai-api-key-here
MODEL_NAME=gpt-3.5-turbo
FACEPP_API_KEY=your-facepp-api-key-here
FACEPP_API_SECRET=your-facepp-api-secret-here
```

## Required Dependencies

Create a `requirements.txt` file with:
```
openai>=1.0.0
python-dotenv>=1.0.0
aiohttp>=3.8.0
asyncio
```

### Optional Dependencies
```
requests>=2.28.0  # For Face++ API integration
Pillow>=9.0.0     # For image processing
```

## Usage

### Running the Application
```bash
python beauty_bot_client.py
```

### Menu Options
1. **AI Beauty Consultation** - Interactive chat with Bella, the AI beauty expert
2. **Photo Analysis** - Upload and analyze facial features for personalized recommendations
3. **Product Recommendations** - Browse curated beauty products
4. **Beauty Profile** - View your saved preferences and analysis results

### Photo Analysis
To analyze a photo, provide the full file path when prompted:
- Windows: `C:\Users\YourName\Pictures\selfie.jpg`
- Mac/Linux: `/Users/YourName/Pictures/selfie.jpg`

## API Keys Setup

### OpenAI API Key
1. Visit [OpenAI API](https://platform.openai.com/)
2. Create an account and generate an API key
3. Add to `.env` file: `OPENAI_API_KEY=your-key-here`

### Face++ API Key (Optional)
1. Visit [Face++ Console](https://console.faceplusplus.com/)
2. Create an account and get API credentials
3. Add to `.env` file:
   ```
   FACEPP_API_KEY=your-api-key
   FACEPP_API_SECRET=your-api-secret
   ```

## Project Structure

```
Beauty-Bot/
├── beauty_bot_client.py          # Main application file
├── beauty_services/
│   └── facepp_analyzer.py        # Face++ integration
├── .env                          # Environment variables
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## Features in Detail

### AI Conversation System
- Context-aware responses that remember previous interactions
- Personalized recommendations based on user preferences
- Smart conversation flow with progress tracking
- Fallback responses when AI is unavailable

### Facial Analysis
- Face shape detection (oval, round, square, heart, diamond)
- Skin type analysis (oily, dry, combination, sensitive, normal)
- Skin tone and undertone identification
- Feature analysis (eye shape, lip shape, etc.)
- Beauty strengths and enhancement areas

### Product Database
- 50+ curated beauty products
- Indian brands: Lakme, Maybelline, L'Oreal, Sugar, MAC, Nykaa
- Price range: ₹299-₹3500
- Categories: Foundation, Concealer, Lipstick, Mascara, Skincare
- Personalized recommendations based on analysis

## Error Handling

The application includes comprehensive error handling:
- **API Failures**: Graceful fallback to mock responses
- **Missing Keys**: Clear instructions for setup
- **File Errors**: Helpful guidance for photo uploads
- **Network Issues**: Retry mechanisms and user notifications

## Mock Mode

When APIs are unavailable, the system operates in enhanced mock mode:
- Realistic facial analysis simulation
- Diverse product recommendations
- Conversation flow continues seamlessly
- Educational value maintained

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Configuration Options

### Environment Variables
- `OPENAI_API_KEY`: OpenAI API key for AI responses
- `MODEL_NAME`: OpenAI model to use (default: gpt-3.5-turbo)
- `FACEPP_API_KEY`: Face++ API key for facial analysis
- `FACEPP_API_SECRET`: Face++ API secret

### Customization
- Modify product database in `_init_enhanced_products()`
- Adjust conversation prompts in `_create_enhanced_system_prompt()`
- Configure analysis parameters in Face++ analyzer

## Troubleshooting

### Common Issues

**1. OpenAI API Key Error**
```
Solution: Add OPENAI_API_KEY to .env file
```

**2. Face++ Analysis Fails**
```
Solution: The app will use enhanced mock analysis automatically
```

**3. Photo Path Not Found**
```
Solution: Use full file path (e.g., C:\Users\Name\Pictures\photo.jpg)
```

**4. Import Errors**
```
Solution: Install all requirements: pip install -r requirements.txt
```

## Security Notes

- Keep API keys secure and never commit them to version control
- The `.env` file should be added to `.gitignore`
- User data is stored locally during session only
- No sensitive information is logged

## Performance

- Async operations for better responsiveness
- Conversation state tracking for context efficiency
- Smart caching of analysis results
- Optimized product recommendation algorithms

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Check the troubleshooting section
- Review error messages for specific guidance
- Ensure all API keys are properly configured
- Verify all dependencies are installed

## Acknowledgments

- OpenAI for language model capabilities
- Face++ for facial analysis technology
- Indian beauty brands for product inspiration
- Python asyncio community for architectural guidance
