#!/usr/bin/env python3
"""
LLM-First Beauty Bot Client
Intelligent beauty consultation with OpenAI as the primary brain
"""

import asyncio
import json
import uuid
import random
import os
import re
from typing import Dict, Any, Optional, List
from datetime import datetime
import logging
from dotenv import load_dotenv

# Load environment variables from .env file (CRITICAL!)
load_dotenv()

# Try to import OpenAI
try:
    from openai import AsyncOpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    print("⚠️ OpenAI not installed. Install with: pip install openai")

# Import Face++ analyzer - FIXED VERSION
try:
    import sys
    # Add current directory to Python path to help with imports
    current_dir = os.path.dirname(os.path.abspath(__file__))
    if current_dir not in sys.path:
        sys.path.insert(0, current_dir)
        
    from beauty_services.facepp_analyzer import FacePPAnalyzer
    FACEPP_AVAILABLE = True
except ImportError as e:
    FACEPP_AVAILABLE = False
    print(f"⚠️ Face++ analyzer not available: {e}")
    print("⚠️ Will use mock analyzer instead")
    # Create a simple mock class
    class MockFacePPAnalyzer:
        def __init__(self):
            print("⚠️ Using mock Face++ analyzer")
                
        async def analyze_face(self, image_path: str) -> Dict[str, Any]:
            await asyncio.sleep(1)
            return {
                'success': True,
                'mock_mode': True,
                'beauty_profile': {
                    'face_shape': random.choice(['oval', 'round', 'square', 'heart']),
                    'skin_analysis': {'overall_health': 'good', 'skin_type': random.choice(['oily', 'dry', 'combination'])},
                    'beauty_strengths': ['natural_beauty'],
                    'areas_to_enhance': []
                },
                'recommendations': ["You have beautiful features!"],
                'product_suggestions': {
                    'foundation': {'coverage': 'medium', 'finish': 'natural'},
                    'lipstick': {'recommended_colors': ['nude', 'coral']}
                }
            }
        
    # Use mock class
    FacePPAnalyzer = MockFacePPAnalyzer

logger = logging.getLogger(__name__)

class LLMBeautyBotClient:
    """LLM-First Beauty Bot Client with OpenAI as primary brain"""
    
    def __init__(self):
        """Initialize LLM Beauty Bot Client"""
        self.connected = False
        self.users = {}  # In-memory user storage
        self.products = self._init_sample_products()
        self.conversation_history = []
        self.user_face_analysis = {}  # Store face analysis results
        
        # Initialize OpenAI client (PRIORITY)
        self.openai_client = None
        self.llm_available = self._init_openai_client()
        
        # Initialize Face++ analyzer
        self.face_analyzer = None
        self._init_face_analyzer()
        
    def _init_openai_client(self):
        """Initialize OpenAI client with priority"""
        try:
            if not OPENAI_AVAILABLE:
                print("❌ OpenAI library not available. Install with: pip install openai")
                return False
                
            # Check for API key
            api_key = os.getenv('OPENAI_API_KEY')
            if not api_key:
                print("❌ OpenAI API key not found!")
                print("💡 Create a .env file with: OPENAI_API_KEY=your-key-here")
                print("🔄 Will use basic fallback responses instead")
                return False
                
            # Initialize client
            self.openai_client = AsyncOpenAI(api_key=api_key)
            print("✅ OpenAI LLM Brain initialized - Smart conversations enabled!")
            return True
            
        except Exception as e:
            print(f"❌ OpenAI initialization failed: {e}")
            print("🔄 Using fallback responses instead")
            return False
    
    def _init_face_analyzer(self):
        """Initialize Face++ analyzer"""
        try:
            self.face_analyzer = FacePPAnalyzer()
            if FACEPP_AVAILABLE:
                print("✅ Face++ analyzer initialized")
            else:
                print("⚠️ Using mock Face++ analyzer")
        except Exception as e:
            print(f"⚠️ Face++ initialization failed: {e}")
            # Fallback to simple mock
            class SimpleMockAnalyzer:
                async def analyze_face(self, image_path: str):
                    await asyncio.sleep(1)
                    return {
                        'success': True,
                        'mock_mode': True,
                        'beauty_profile': {
                            'face_shape': random.choice(['oval', 'round', 'square']),
                            'skin_analysis': {'overall_health': 'good', 'skin_type': random.choice(['oily', 'dry', 'combination'])},
                            'beauty_strengths': ['natural_beauty']
                        },
                        'recommendations': ["You look great!"],
                        'product_suggestions': {
                            'foundation': {'coverage': 'medium', 'finish': 'natural'},
                            'lipstick': {'recommended_colors': ['natural']}
                        }
                    }
            self.face_analyzer = SimpleMockAnalyzer()
        
    def _detect_image_path(self, user_input: str) -> Optional[str]:
        """Detect if user input contains an ACTUAL image path"""
        # Only detect REAL file paths, not casual mentions
        image_patterns = [
            r'[A-Za-z]:\\[^<>:"|?*\n\r]+\.(jpg|jpeg|png|bmp|gif)',  # Windows paths like C:\Users\...
            r'/[^<>:"|?*\n\r]+\.(jpg|jpeg|png|bmp|gif)',  # Unix paths like /home/user/...
            r'[A-Za-z]:[\\\/][^<>:"|?*\n\r]*\.(jpg|jpeg|png|bmp|gif)',  # Drive paths
        ]
        
        for pattern in image_patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                return match.group(0).strip()
        return None
    
    def _detect_image_mention(self, user_input: str) -> bool:
        """Detect if user is mentioning they have a picture but didn't provide actual path"""
        casual_mentions = [
            'this is my picture', 'here is my picture', 'my picture', 'here\'s my photo',
            'this is my photo', 'my photo', 'i shared', 'uploaded', 'attached',
            'sent you', 'here it is', 'picture above', 'photo above', 'image above'
        ]
        
        user_lower = user_input.lower().strip()
        return any(mention in user_lower for mention in casual_mentions)
        
    async def connect(self):
        """Connect to services"""
        await asyncio.sleep(0.5)
        self.connected = True
        
    async def cleanup(self):
        """Cleanup client resources"""
        self.connected = False
        
    async def authenticate_user(self, phone_number: str) -> Dict[str, Any]:
        """Authenticate user by phone number"""
        try:
            # Check if user exists
            if phone_number in self.users:
                user_data = self.users[phone_number]
                user_data['total_consultations'] = user_data.get('total_consultations', 0) + 1
                return {
                    "success": True,
                    "user_id": user_data["user_id"],
                    "is_new_user": False,
                    "profile": user_data
                }
            else:
                # Create new user
                user_id = str(uuid.uuid4())
                user_data = {
                    "user_id": user_id,
                    "phone_number": phone_number,
                    "created_at": datetime.now().isoformat(),
                    "total_consultations": 1,
                    "preferences": {},
                    "beauty_profile": {
                        "skin_type": "unknown",
                        "concerns": [],
                        "favorite_brands": [],
                        "budget_range": "medium",
                        "style_preference": "natural"
                    },
                    "consultation_history": []
                }
                self.users[phone_number] = user_data
                
                return {
                    "success": True,
                    "user_id": user_id,
                    "is_new_user": True,
                    "profile": user_data
                }
                
        except Exception as e:
            return {
                "success": False,
                "message": f"Authentication error: {str(e)}"
            }
    
    async def analyze_photo(self, image_path: str, user_id: str) -> Dict[str, Any]:
        """Analyze user photo using Face++ and store results"""
        
        try:
            print("🔍 Analyzing your photo...")
            
            # Use Face++ to analyze the image
            analysis_result = await self.face_analyzer.analyze_face(image_path)
            
            if analysis_result.get('success'):
                # Store analysis for this user
                self.user_face_analysis[user_id] = analysis_result
                
                # Update user beauty profile with analysis
                await self._update_user_profile_from_analysis(user_id, analysis_result)
                
                return analysis_result
            else:
                return {
                    'success': False,
                    'error': analysis_result.get('error', 'Could not analyze photo'),
                    'message': analysis_result.get('recommendations', 'Please try with a clearer photo')
                }
        
        except Exception as e:
            logger.error(f"Photo analysis error: {e}")
            return {
                'success': False,
                'error': str(e),
                'message': 'I had trouble analyzing your photo. Could you try again with a clear selfie?'
            }
    
    async def _update_user_profile_from_analysis(self, user_id: str, analysis: Dict[str, Any]):
        """Update user profile based on Face++ analysis"""
        
        try:
            # Find user by user_id
            user_phone = None
            for phone, user_data in self.users.items():
                if user_data.get('user_id') == user_id:
                    user_phone = phone
                    break
            
            if not user_phone:
                return
            
            beauty_profile = analysis.get('beauty_profile', {})
            skin_analysis = beauty_profile.get('skin_analysis', {})
            
            # Update user's beauty profile
            self.users[user_phone]['beauty_profile'].update({
                'face_shape': beauty_profile.get('face_shape', 'unknown'),
                'skin_condition': skin_analysis.get('overall_health', 'unknown'),
                'skin_type': skin_analysis.get('skin_type', 'unknown'),
                'main_concerns': beauty_profile.get('areas_to_enhance', []),
                'strengths': beauty_profile.get('beauty_strengths', []),
                'recommended_routine': skin_analysis.get('recommended_routine', []),
                'analysis_date': datetime.now().isoformat()
            })
            
        except Exception as e:
            logger.error(f"Profile update error: {e}")
    
    async def process_beauty_query_with_ai(self, query: str, session_data: Dict = None) -> str:
        """Process beauty consultation query - LLM FIRST approach with proper image handling"""
        try:
            phone_number = session_data.get('phone_number') if session_data else None
            user_id = session_data.get('profile', {}).get('user_id') if session_data else None
            
            # Store in conversation history
            self.conversation_history.append({
                'role': 'user',
                'content': query,
                'timestamp': datetime.now()
            })
            
            # Check if user shared an actual image path
            image_path = self._detect_image_path(query)
            if image_path and user_id:
                print(f"🔍 Found image path: {image_path}")
                analysis_result = await self.analyze_photo(image_path, user_id)
                
                if analysis_result.get('success'):
                    # Generate response about successful analysis
                    bp = analysis_result.get('beauty_profile', {})
                    face_shape = bp.get('face_shape', 'beautiful')
                    skin_analysis = bp.get('skin_analysis', {})
                    skin_type = skin_analysis.get('skin_type', 'normal')
                    strengths = bp.get('beauty_strengths', [])
                    
                    response = f"✨ Amazing! I've analyzed your photo and here's what I found:\n\n" \
                              f"👤 Face Shape: {face_shape.title()}\n" \
                              f"🌟 Skin Type: {skin_type.title()}\n"
                    
                    if strengths:
                        response += f"💫 Your Beauty Strengths: {', '.join(strengths)}\n"
                    
                    response += f"\n🎨 Based on your analysis, I can now recommend specific products that will enhance your natural beauty!\n" \
                               f"What are you most interested in? Foundation, lipstick, complete makeup look, or skincare routine? 💄"
                else:
                    response = f"I couldn't analyze that photo. {analysis_result.get('message', 'Please try with a clearer selfie!')} 📸"
                
                # Store response
                self.conversation_history.append({
                    'role': 'assistant',
                    'content': response,
                    'timestamp': datetime.now()
                })
                
                return response
            
            # Check if user is mentioning they have a picture but didn't provide actual path
            elif self._detect_image_mention(query):
                response = "I'd love to analyze your photo! 📸 Please share the full file path to your image.\n\n" \
                          "💡 Example formats:\n" \
                          "• Windows: C:\\Users\\YourName\\Pictures\\selfie.jpg\n" \
                          "• Mac/Linux: /Users/YourName/Pictures/selfie.jpg\n\n" \
                          "Once I have the actual file path, I can analyze your features and give you personalized recommendations! ✨"
                
                # Store response
                self.conversation_history.append({
                    'role': 'assistant',
                    'content': response,
                    'timestamp': datetime.now()
                })
                
                return response
            
            # TRY LLM FIRST (Priority)
            if self.llm_available and self.openai_client:
                try:
                    response = await self._get_llm_response(query, session_data)
                    
                    # Store LLM response in history
                    self.conversation_history.append({
                        'role': 'assistant',
                        'content': response,
                        'timestamp': datetime.now()
                    })
                    
                    return response
                    
                except Exception as e:
                    print(f"⚠️ LLM temporarily unavailable: {e}")
                    # Fall through to backup
            
            # BACKUP: Simple fallback only if LLM fails
            return await self._get_simple_fallback_response(query, session_data)
                
        except Exception as e:
            logger.error(f"Beauty query processing error: {e}")
            return "I'm having a moment of confusion! 😅 Could you ask me again? I'm here to help make you look absolutely stunning! ✨"
    
    async def _get_llm_response(self, query: str, session_data: Dict = None) -> str:
        """Get response from LLM with full context"""
        try:
            # Get user context
            user_id = session_data.get('profile', {}).get('user_id') if session_data else None
            face_analysis = self.user_face_analysis.get(user_id, {}) if user_id else {}
            
            # Build comprehensive prompt
            system_prompt = self._create_llm_system_prompt(session_data, face_analysis)
            user_prompt = self._create_llm_user_prompt(query, session_data, face_analysis)
            
            # Get LLM response
            model_name = os.getenv('MODEL_NAME', 'gpt-3.5-turbo')
            
            response = await self.openai_client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=400,
                temperature=0.7,
                timeout=30.0
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"LLM API error: {e}")
            raise e  # Re-raise to trigger fallback
    
    def _create_llm_system_prompt(self, session_data: Dict = None, face_analysis: Dict = None) -> str:
        """Create comprehensive LLM system prompt"""
        
        profile = session_data.get('profile', {}) if session_data else {}
        phone = session_data.get('phone_number', 'Unknown') if session_data else 'Unknown'
        beauty_profile = profile.get('beauty_profile', {})
        
        # Build conversation history context
        conversation_context = ""
        if len(self.conversation_history) > 1:
            conversation_context = "\n\nCONVERSATION HISTORY:\n"
            for msg in self.conversation_history[-6:]:  # Last 3 exchanges
                role = "User" if msg['role'] == 'user' else "You (Bella)"
                conversation_context += f"{role}: {msg['content']}\n"
        
        # Face analysis context
        face_context = ""
        if face_analysis and face_analysis.get('success'):
            bp = face_analysis.get('beauty_profile', {})
            skin = bp.get('skin_analysis', {})
            
            face_context = f"""
ACTUAL FACE ANALYSIS RESULTS AVAILABLE:
- Face Shape: {bp.get('face_shape', 'Not analyzed')}
- Skin Type: {skin.get('skin_type', 'Not analyzed')}  
- Skin Health: {skin.get('overall_health', 'Not analyzed')}
- Skin Concerns: {', '.join(bp.get('areas_to_enhance', ['None identified']))}
- Beauty Strengths: {', '.join(bp.get('beauty_strengths', ['Natural beauty']))}
- Recommended Routine: {', '.join(skin.get('recommended_routine', ['Basic routine']))}"""
        else:
            face_context = "\nNO FACE ANALYSIS AVAILABLE YET - User has not provided a valid image path for analysis."
        
        # Product database context
        product_context = f"""
AVAILABLE PRODUCTS DATABASE:
- {len(self.products)} products available
- Categories: Foundation, Concealer, Lipstick, Mascara, Skincare, Primer, Blush, Eyeshadow
- Price Range: ₹299-₹3500
- Brands: Lakme, Maybelline, L'Oreal, Nykaa, Sugar Cosmetics, MAC, Revlon, etc."""

        system_prompt = f"""You are Bella, an expert beauty consultant with access to advanced facial analysis and a comprehensive product database. You provide personalized beauty advice through natural, flowing conversations.

USER PROFILE:
- Phone: {phone}
- Total consultations: {profile.get('total_consultations', 0)}
- Style Preference: {beauty_profile.get('style_preference', 'Natural')}
- Budget Range: {beauty_profile.get('budget_range', 'Medium')}
- Known Concerns: {', '.join(beauty_profile.get('concerns', ['None specified']))}

{face_context}

{product_context}

{conversation_context}

CORE PERSONALITY:
- Warm, enthusiastic, and knowledgeable beauty expert
- Conversational and engaging like a best friend
- Uses emojis naturally but not excessively (💄✨💕🌸)
- Remembers and builds on previous conversation points
- Never repeats the same response twice

CRITICAL RESPONSE RULES:
1. **NO FAKE ANALYSIS**: NEVER claim to analyze a photo unless you have ACTUAL Face++ analysis results
2. **ACTUAL FILE PATHS ONLY**: Only process images when user provides real file paths (C:\\Users\\... etc.)
3. **NO REDUNDANCY**: Never ask the same question twice or give identical responses
4. **PROGRESS FORWARD**: Each response should move toward helpful recommendations
5. **USE ANALYSIS WHEN AVAILABLE**: Reference specific features ONLY when face analysis exists
6. **BE SPECIFIC**: Give actual product names with Indian prices in ₹
7. **PICTURE INTEGRATION**: If no actual photo analysis, suggest providing file path

RESPONSE STRATEGY:
- If user mentions having a picture but no file path: Ask for actual file path
- If photo analysis complete: Use facial features to recommend specific products  
- If user gives vague responses: Ask specific follow-up questions
- NEVER say "based on your analysis" unless analysis actually exists
- Always explain WHY you're recommending something (skin type, features, or general benefits)

PRODUCT RECOMMENDATIONS FORMAT:
- Specific product names with brands
- Prices in Indian Rupees (₹)
- Why it's suitable for their needs
- Application tips if relevant
- Alternative options at different price points

Remember: You're having a flowing conversation, not a rigid Q&A. Make each response feel natural and build on what came before! Be honest about what you can and cannot see."""

        return system_prompt
    
    def _create_llm_user_prompt(self, query: str, session_data: Dict = None, face_analysis: Dict = None) -> str:
        """Create contextual user prompt for LLM"""
        
        # Analyze what the user has told us so far
        user_info = self._extract_user_information()
        
        # Check if we have real analysis
        has_real_analysis = face_analysis and face_analysis.get('success')
        
        user_prompt = f"""Current user query: "{query}"

CONTEXT INFORMATION:
{user_info}

ANALYSIS STATUS: {'✅ Real face analysis available' if has_real_analysis else '❌ No face analysis available yet'}

Please provide a helpful, conversational response that:
1. Acknowledges what the user just said
2. Builds on our conversation history (don't repeat previous questions)
3. Progresses toward helpful beauty recommendations
4. Feels natural and flowing, like chatting with a friend
5. Is HONEST about what analysis is available

If the user is asking for recommendations and you have face analysis, provide specific product suggestions based on their actual features. If you need more information or don't have analysis yet, ask follow-up questions that build on what you already know."""

        return user_prompt
    
    def _extract_user_information(self) -> str:
        """Extract what we know about the user from conversation history"""
        
        if not self.conversation_history:
            return "This is the start of our conversation."
        
        user_messages = [msg['content'].lower() for msg in self.conversation_history if msg['role'] == 'user']
        all_user_text = ' '.join(user_messages)
        
        info_extracted = []
        
        # Check for skin type
        if any(word in all_user_text for word in ['oily', 'dry', 'combination', 'sensitive']):
            for word in ['oily', 'dry', 'combination', 'sensitive']:
                if word in all_user_text:
                    info_extracted.append(f"Skin type: {word}")
                    break
        
        # Check for coverage preference
        if any(word in all_user_text for word in ['light', 'medium', 'full', 'heavy', 'natural']):
            coverage_words = [word for word in ['light', 'medium', 'full', 'heavy', 'natural'] if word in all_user_text]
            if coverage_words:
                info_extracted.append(f"Coverage preference: {coverage_words[0]}")
        
        # Check for budget mentions
        budget_mentions = []
        if any(word in all_user_text for word in ['budget', 'price', 'cheap', 'expensive', 'affordable']):
            budget_mentions.append("Budget mentioned")
        if any(word in all_user_text for word in ['500', '1000', '1500', '2000']):
            numbers = [word for word in ['500', '1000', '1500', '2000'] if word in all_user_text]
            budget_mentions.append(f"Price range: ₹{numbers[0]}")
        
        if budget_mentions:
            info_extracted.extend(budget_mentions)
        
        # Check for occasions
        occasions = [word for word in ['party', 'wedding', 'daily', 'work', 'office'] if word in all_user_text]
        if occasions:
            info_extracted.append(f"Occasion: {occasions[0]}")
        
        # Check for product interests
        products = [word for word in ['foundation', 'lipstick', 'mascara', 'skincare', 'concealer'] if word in all_user_text]
        if products:
            info_extracted.append(f"Interested in: {', '.join(products)}")
        
        if info_extracted:
            return "What we know so far: " + " | ".join(info_extracted)
        else:
            return "User is asking for beauty advice but hasn't provided specific details yet."
    
    async def _get_simple_fallback_response(self, query: str, session_data: Dict = None) -> str:
        """Simple fallback when LLM is unavailable"""
        
        query_lower = query.lower()
        
        # Check if user is mentioning picture without actual path
        if self._detect_image_mention(query):
            return "I'd love to analyze your photo! 📸 Please share the full file path to your image.\n\n" \
                   "💡 Example: C:\\Users\\YourName\\Pictures\\selfie.jpg\n\n" \
                   "Once I have the actual file path, I can analyze your features and give personalized recommendations! ✨"
        
        # Extract conversation context
        user_info = self._extract_user_information()
        
        # Check if we have REAL analysis (not just claims)
        user_id = session_data.get('profile', {}).get('user_id') if session_data else None
        has_real_analysis = user_id and user_id in self.user_face_analysis and self.user_face_analysis[user_id].get('success')
        
        if has_real_analysis:
            # We have actual analysis - use it
            analysis = self.user_face_analysis[user_id]
            bp = analysis.get('beauty_profile', {})
            skin_type = bp.get('skin_analysis', {}).get('skin_type', 'normal')
            face_shape = bp.get('face_shape', 'beautiful')
            
            if 'foundation' in query_lower:
                return f"Perfect! Based on your actual photo analysis - {face_shape} face shape and {skin_type} skin - I recommend:\n\n💄 **Lakme Absolute Matte Foundation** (₹950) - Great for your skin type\n💄 **Maybelline Fit Me Foundation** (₹499) - Budget-friendly option\n\nBoth will enhance your natural features beautifully! ✨"
            
            elif any(word in query_lower for word in ['yes', 'give', 'recommend']):
                return f"Wonderful! Based on your photo analysis:\n\n🌟 Your {face_shape} face with {skin_type} skin is perfect for:\n💄 Foundation: {bp.get('product_suggestions', {}).get('foundation', {}).get('coverage', 'medium')} coverage\n💋 Lipstick: {', '.join(bp.get('product_suggestions', {}).get('lipstick', {}).get('recommended_colors', ['natural']))} shades\n\nWhat interests you most - foundation, lipstick, or complete look? ✨"
        
        else:
            # No real analysis available - be honest
            if any(word in query_lower for word in ['foundation', 'lipstick', 'makeup', 'recommend']):
                return "I'd love to give you truly personalized recommendations! 📸 Share your photo file path (like C:\\Users\\YourName\\Pictures\\selfie.jpg) and I'll analyze your unique features to suggest perfect products just for YOU! ✨\n\nOr I can give general recommendations if you tell me your skin type and preferences? 💄"
            
            elif any(word in query_lower for word in ['yes', 'give', 'sure']):
                return "Great! To give you the BEST recommendations, I have two options:\n\n📸 **Personalized**: Share your photo file path for analysis-based recommendations\n💄 **General**: Tell me your skin type (oily/dry/combination) and I'll suggest suitable products\n\nWhich would you prefer? ✨"
        
        # Progressive conversation based on what's missing
        if 'foundation' in query_lower and 'skin type' not in user_info:
            return "Great choice! For the perfect foundation match, what's your skin type - oily, dry, combination, or sensitive? 💄"
        
        elif any(word in query_lower for word in ['product', 'recommendation']):
            return "Perfect! To give you the best recommendations, tell me: Are you looking for everyday makeup, special occasion looks, or skincare? And what's your skin type? 🌟"
        
        else:
            return "I'm excited to help with your beauty journey! ✨ What specific look or products are you interested in today? 💄"
    
    async def get_personalized_product_recommendations(self, user_id: str, category: str = None, occasion: str = None) -> List[Dict[str, Any]]:
        """Get personalized product recommendations"""
        
        try:
            # Get user's face analysis
            face_analysis = self.user_face_analysis.get(user_id, {})
            
            # Filter products
            filtered_products = self.products.copy()
            
            if category:
                filtered_products = [p for p in filtered_products if p['category'].lower() == category.lower()]
            
            if occasion:
                filtered_products = [p for p in filtered_products if occasion in p.get('occasions', [])]
            
            # Rank and personalize
            for product in filtered_products[:5]:
                product['personalization_reason'] = self._get_personalization_reason(product, face_analysis)
                product['confidence_score'] = random.uniform(0.8, 0.98)
            
            return filtered_products[:5]
        
        except Exception as e:
            logger.error(f"Recommendation error: {e}")
            return self.products[:5]
    
    def _get_personalization_reason(self, product: Dict, face_analysis: Dict) -> str:
        """Generate personalization reason"""
        
        if not face_analysis.get('success'):
            return "Great quality product suitable for most users"
        
        beauty_profile = face_analysis.get('beauty_profile', {})
        face_shape = beauty_profile.get('face_shape')
        skin_analysis = beauty_profile.get('skin_analysis', {})
        skin_type = skin_analysis.get('skin_type')
        
        if face_shape and product['category'] == 'foundation':
            return f"Perfect for {face_shape} face shapes with {skin_type} skin - enhances your natural features"
        
        return f"Matches your skin analysis - {random.choice(['hydrating formula', 'long-lasting wear', 'buildable coverage'])}"
    
    def _init_sample_products(self):
        """Initialize product database"""
        brands = ['Lakme', 'Maybelline', 'L\'Oreal', 'Nykaa', 'Sugar Cosmetics', 'MAC', 'Revlon']
        categories = ['foundation', 'concealer', 'lipstick', 'mascara', 'skincare', 'primer']
        
        products = []
        for i in range(50):
            category = random.choice(categories)
            brand = random.choice(brands)
            
            price = random.randint(299, 2500)
            if brand in ['MAC']:
                price = random.randint(1500, 3500)
            
            product = {
                'id': str(uuid.uuid4()),
                'name': f"{brand} {random.choice(['Pro', 'HD', 'Matte', 'Natural'])} {category.title()}",
                'category': category,
                'brand': brand,
                'price': price,
                'rating': round(random.uniform(3.8, 4.9), 1),
                'occasions': random.sample(['daily', 'party', 'wedding'], k=2)
            }
            products.append(product)
        
        return products


# For backward compatibility, create alias
BeautyBotClient = LLMBeautyBotClient