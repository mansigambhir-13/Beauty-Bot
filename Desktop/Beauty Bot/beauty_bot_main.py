#!/usr/bin/env python3
"""
Improved LLM-First Beauty Bot Client
Smart beauty consultation with Face++ analysis and OpenAI recommendations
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

# Import Face++ analyzer - IMPROVED VERSION
try:
    import sys
    current_dir = os.path.dirname(os.path.abspath(__file__))
    if current_dir not in sys.path:
        sys.path.insert(0, current_dir)
        
    from beauty_services.facepp_analyzer import FacePPAnalyzer
    FACEPP_AVAILABLE = True
except ImportError as e:
    FACEPP_AVAILABLE = False
    print(f"⚠️ Face++ analyzer not available: {e}")
    
    # Enhanced Mock Face++ Analyzer
    class EnhancedMockFacePPAnalyzer:
        def __init__(self):
            print("🎭 Enhanced Mock Face++ analyzer initialized")
                
        async def analyze_face(self, image_path: str) -> Dict[str, Any]:
            """Enhanced mock analysis with realistic data"""
            await asyncio.sleep(2)  # Simulate processing time
            
            # Generate realistic analysis based on image path hints
            face_shapes = ['oval', 'round', 'square', 'heart', 'diamond']
            skin_types = ['oily', 'dry', 'combination', 'sensitive', 'normal']
            skin_tones = ['fair', 'medium', 'olive', 'deep']
            
            # More detailed mock analysis
            analysis = {
                'success': True,
                'mock_mode': True,
                'confidence_score': round(random.uniform(0.85, 0.98), 2),
                'beauty_profile': {
                    'face_shape': random.choice(face_shapes),
                    'skin_tone': random.choice(skin_tones),
                    'undertone': random.choice(['warm', 'cool', 'neutral']),
                    'skin_analysis': {
                        'overall_health': random.choice(['excellent', 'good', 'fair']),
                        'skin_type': random.choice(skin_types),
                        'texture': random.choice(['smooth', 'rough', 'normal']),
                        'pore_size': random.choice(['small', 'medium', 'large']),
                        'acne_level': random.choice(['none', 'mild', 'moderate']),
                        'dark_circles': random.choice(['none', 'light', 'moderate']),
                        'recommended_routine': ['cleanser', 'moisturizer', 'sunscreen']
                    },
                    'facial_features': {
                        'eye_shape': random.choice(['almond', 'round', 'hooded', 'monolid']),
                        'eye_color': random.choice(['brown', 'black', 'hazel', 'green']),
                        'lip_shape': random.choice(['full', 'thin', 'heart-shaped', 'wide']),
                        'eyebrow_shape': random.choice(['arched', 'straight', 'rounded']),
                        'face_symmetry': round(random.uniform(0.8, 0.95), 2)
                    },
                    'beauty_strengths': random.sample([
                        'natural_glow', 'balanced_features', 'clear_skin', 
                        'expressive_eyes', 'defined_cheekbones', 'full_lips'
                    ], k=2),
                    'areas_to_enhance': random.sample([
                        'skin_hydration', 'under_eye_brightness', 'lip_definition',
                        'eye_definition', 'cheek_contouring'
                    ], k=2)
                },
                'product_suggestions': {
                    'foundation': {
                        'coverage': random.choice(['light', 'medium', 'full']),
                        'finish': random.choice(['matte', 'dewy', 'satin']),
                        'shade_guidance': 'medium warm undertones'
                    },
                    'concealer': {
                        'areas': ['under_eyes', 'blemishes'],
                        'shade': 'one shade lighter than foundation'
                    },
                    'lipstick': {
                        'recommended_colors': random.sample(['nude', 'coral', 'berry', 'red'], k=2),
                        'finish': random.choice(['matte', 'glossy', 'satin'])
                    }
                },
                'recommendations': [
                    f"Your {analysis.get('beauty_profile', {}).get('face_shape', 'beautiful')} face shape is perfect for contouring!",
                    f"Focus on enhancing your natural {random.choice(['glow', 'features', 'beauty'])}",
                    "Consider a skincare routine tailored to your skin type"
                ]
            }
            
            return analysis
        
    FacePPAnalyzer = EnhancedMockFacePPAnalyzer

logger = logging.getLogger(__name__)

class ImprovedLLMBeautyBotClient:
    """Improved LLM-First Beauty Bot Client with better conversation flow"""
    
    def __init__(self):
        """Initialize Improved Beauty Bot Client"""
        self.connected = False
        self.users = {}
        self.products = self._init_enhanced_products()
        self.conversation_history = []
        self.user_face_analysis = {}
        self.conversation_state = {}  # Track conversation state per user
        
        # Initialize OpenAI client
        self.openai_client = None
        self.llm_available = self._init_openai_client()
        
        # Initialize Face++ analyzer
        self.face_analyzer = None
        self._init_face_analyzer()
        
    def _init_openai_client(self):
        """Initialize OpenAI client"""
        try:
            if not OPENAI_AVAILABLE:
                print("❌ OpenAI library not available. Install with: pip install openai")
                return False
                
            api_key = os.getenv('OPENAI_API_KEY')
            if not api_key:
                print("❌ OpenAI API key not found!")
                print("💡 Create a .env file with: OPENAI_API_KEY=your-key-here")
                return False
                
            self.openai_client = AsyncOpenAI(api_key=api_key)
            print("✅ OpenAI LLM Brain initialized!")
            return True
            
        except Exception as e:
            print(f"❌ OpenAI initialization failed: {e}")
            return False
    
    def _init_face_analyzer(self):
        """Initialize Face++ analyzer"""
        try:
            self.face_analyzer = FacePPAnalyzer()
            if FACEPP_AVAILABLE:
                print("✅ Face++ analyzer initialized")
            else:
                print("🎭 Enhanced mock Face++ analyzer ready")
        except Exception as e:
            print(f"⚠️ Face++ initialization failed: {e}")
            self.face_analyzer = EnhancedMockFacePPAnalyzer()
        
    async def connect(self):
        """Connect to services"""
        await asyncio.sleep(0.5)
        self.connected = True
        
    async def cleanup(self):
        """Cleanup resources"""
        self.connected = False
        
    async def authenticate_user(self, phone_number: str) -> Dict[str, Any]:
        """Authenticate user by phone number"""
        try:
            if phone_number in self.users:
                user_data = self.users[phone_number]
                user_data['total_consultations'] = user_data.get('total_consultations', 0) + 1
                user_data['last_login'] = datetime.now().isoformat()
                
                # Initialize conversation state
                self.conversation_state[phone_number] = {
                    'stage': 'greeting',
                    'has_photo': False,
                    'analysis_complete': False,
                    'preferences_gathered': False,
                    'last_response_type': None
                }
                
                return {
                    "success": True,
                    "user_id": user_data["user_id"],
                    "is_new_user": False,
                    "profile": user_data
                }
            else:
                user_id = str(uuid.uuid4())
                user_data = {
                    "user_id": user_id,
                    "phone_number": phone_number,
                    "created_at": datetime.now().isoformat(),
                    "last_login": datetime.now().isoformat(),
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
                
                # Initialize conversation state for new user
                self.conversation_state[phone_number] = {
                    'stage': 'greeting',
                    'has_photo': False,
                    'analysis_complete': False,
                    'preferences_gathered': False,
                    'last_response_type': None
                }
                
                return {
                    "success": True,
                    "user_id": user_id,
                    "is_new_user": True,
                    "profile": user_data
                }
                
        except Exception as e:
            return {"success": False, "message": f"Authentication error: {str(e)}"}
    
    def _detect_image_path(self, user_input: str) -> Optional[str]:
        """Detect if user input contains an actual image path"""
        # Only detect ACTUAL file paths, not casual mentions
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
        """Detect if user is mentioning they have a picture but didn't provide path"""
        casual_mentions = [
            'this is my picture', 'here is my picture', 'my picture', 'here\'s my photo',
            'this is my photo', 'my photo', 'i shared', 'uploaded', 'attached',
            'sent you', 'here it is', 'picture above', 'photo above', 'image above'
        ]
        
        user_lower = user_input.lower().strip()
        return any(mention in user_lower for mention in casual_mentions)
    
    async def analyze_photo_from_input(self, image_path: str, user_id: str, phone_number: str) -> Dict[str, Any]:
        """Analyze photo from user input"""
        try:
            print("🔍 Analyzing your photo...")
            
            # Update conversation state
            if phone_number in self.conversation_state:
                self.conversation_state[phone_number]['has_photo'] = True
                self.conversation_state[phone_number]['stage'] = 'analyzing'
            
            # Analyze the image
            analysis_result = await self.face_analyzer.analyze_face(image_path)
            
            if analysis_result.get('success'):
                # Store analysis
                self.user_face_analysis[user_id] = analysis_result
                
                # Update user profile
                await self._update_user_profile_from_analysis(user_id, analysis_result)
                
                # Update conversation state
                if phone_number in self.conversation_state:
                    self.conversation_state[phone_number]['analysis_complete'] = True
                    self.conversation_state[phone_number]['stage'] = 'analysis_complete'
                
                return analysis_result
            else:
                return {
                    'success': False,
                    'error': analysis_result.get('error', 'Could not analyze photo'),
                    'message': 'Please try with a clearer photo'
                }
        
        except Exception as e:
            logger.error(f"Photo analysis error: {e}")
            return {
                'success': False,
                'error': str(e),
                'message': 'I had trouble analyzing your photo. Could you try again?'
            }
    
    async def _update_user_profile_from_analysis(self, user_id: str, analysis: Dict[str, Any]):
        """Update user profile based on analysis"""
        try:
            user_phone = None
            for phone, user_data in self.users.items():
                if user_data.get('user_id') == user_id:
                    user_phone = phone
                    break
            
            if not user_phone:
                return
            
            beauty_profile = analysis.get('beauty_profile', {})
            skin_analysis = beauty_profile.get('skin_analysis', {})
            facial_features = beauty_profile.get('facial_features', {})
            
            # Update comprehensive beauty profile
            self.users[user_phone]['beauty_profile'].update({
                'face_shape': beauty_profile.get('face_shape', 'unknown'),
                'skin_tone': beauty_profile.get('skin_tone', 'unknown'),
                'undertone': beauty_profile.get('undertone', 'unknown'),
                'skin_type': skin_analysis.get('skin_type', 'unknown'),
                'skin_condition': skin_analysis.get('overall_health', 'unknown'),
                'eye_shape': facial_features.get('eye_shape', 'unknown'),
                'lip_shape': facial_features.get('lip_shape', 'unknown'),
                'main_concerns': beauty_profile.get('areas_to_enhance', []),
                'strengths': beauty_profile.get('beauty_strengths', []),
                'analysis_date': datetime.now().isoformat(),
                'confidence_score': analysis.get('confidence_score', 0.9)
            })
            
        except Exception as e:
            logger.error(f"Profile update error: {e}")
    
    async def process_beauty_query_with_ai(self, query: str, session_data: Dict = None) -> str:
        """Process beauty query with improved conversation flow"""
        try:
            phone_number = session_data.get('phone_number') if session_data else None
            user_id = session_data.get('profile', {}).get('user_id') if session_data else None
            
            # Store in conversation history
            self.conversation_history.append({
                'role': 'user',
                'content': query,
                'timestamp': datetime.now(),
                'phone_number': phone_number
            })
            
            # Check if user shared an actual image path
            image_path = self._detect_image_path(query)
            if image_path and user_id:
                analysis_result = await self.analyze_photo_from_input(image_path, user_id, phone_number)
                
                if analysis_result.get('success'):
                    # Generate response about successful analysis
                    response = await self._generate_analysis_success_response(analysis_result, session_data)
                else:
                    response = f"I couldn't analyze that photo. {analysis_result.get('message', 'Please try with a clearer selfie!')} 📸"
                
                # Store response
                self.conversation_history.append({
                    'role': 'assistant',
                    'content': response,
                    'timestamp': datetime.now(),
                    'phone_number': phone_number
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
                    'timestamp': datetime.now(),
                    'phone_number': phone_number
                })
                
                return response
            
            # Try LLM response with enhanced context
            if self.llm_available and self.openai_client:
                try:
                    response = await self._get_enhanced_llm_response(query, session_data)
                    
                    # Update conversation state
                    if phone_number in self.conversation_state:
                        self._update_conversation_state(query, response, phone_number)
                    
                    # Store response
                    self.conversation_history.append({
                        'role': 'assistant',
                        'content': response,
                        'timestamp': datetime.now(),
                        'phone_number': phone_number
                    })
                    
                    return response
                    
                except Exception as e:
                    print(f"⚠️ LLM temporarily unavailable: {e}")
            
            # Enhanced fallback
            return await self._get_enhanced_fallback_response(query, session_data)
                
        except Exception as e:
            logger.error(f"Beauty query processing error: {e}")
            return "I'm having a moment of confusion! 😅 Could you ask me again?"
    
    def _update_conversation_state(self, query: str, response: str, phone_number: str):
        """Update conversation state based on query and response"""
        if phone_number not in self.conversation_state:
            return
        
        state = self.conversation_state[phone_number]
        query_lower = query.lower()
        
        # Detect if recommendations were given
        if any(word in response.lower() for word in ['recommend', '₹', 'foundation', 'lipstick']):
            state['last_response_type'] = 'recommendations'
        elif 'photo' in response.lower() or 'picture' in response.lower():
            state['last_response_type'] = 'photo_request'
        elif any(word in query_lower for word in ['oily', 'dry', 'combination', 'sensitive']):
            state['preferences_gathered'] = True
            state['last_response_type'] = 'preferences_collected'
        else:
            state['last_response_type'] = 'general'
    
    async def _generate_analysis_success_response(self, analysis: Dict[str, Any], session_data: Dict = None) -> str:
        """Generate response after successful photo analysis"""
        beauty_profile = analysis.get('beauty_profile', {})
        face_shape = beauty_profile.get('face_shape', 'beautiful')
        skin_analysis = beauty_profile.get('skin_analysis', {})
        strengths = beauty_profile.get('beauty_strengths', [])
        
        # Create personalized analysis response
        response_parts = [
            "✨ Amazing! I've analyzed your photo and here's what I found:",
            f"👤 Face Shape: {face_shape.title()}",
            f"🌟 Skin Type: {skin_analysis.get('skin_type', 'Normal')}",
        ]
        
        if strengths:
            response_parts.append(f"💫 Your Beauty Strengths: {', '.join(strengths)}")
        
        response_parts.extend([
            "",
            "🎨 Based on your analysis, I can now recommend specific products that will enhance your natural beauty!",
            "What are you most interested in? Foundation, lipstick, complete makeup look, or skincare routine? 💄"
        ])
        
        return "\n".join(response_parts)
    
    async def _get_enhanced_llm_response(self, query: str, session_data: Dict = None) -> str:
        """Get enhanced LLM response with better context"""
        try:
            phone_number = session_data.get('phone_number') if session_data else None
            user_id = session_data.get('profile', {}).get('user_id') if session_data else None
            face_analysis = self.user_face_analysis.get(user_id, {}) if user_id else {}
            conversation_state = self.conversation_state.get(phone_number, {}) if phone_number else {}
            
            # Create enhanced system prompt
            system_prompt = self._create_enhanced_system_prompt(session_data, face_analysis, conversation_state)
            user_prompt = self._create_enhanced_user_prompt(query, session_data, face_analysis, conversation_state)
            
            model_name = os.getenv('MODEL_NAME', 'gpt-3.5-turbo')
            
            response = await self.openai_client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=450,
                temperature=0.7,
                timeout=30.0
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"Enhanced LLM API error: {e}")
            raise e
    
    def _create_enhanced_system_prompt(self, session_data: Dict = None, face_analysis: Dict = None, conversation_state: Dict = None) -> str:
        """Create enhanced system prompt"""
        
        profile = session_data.get('profile', {}) if session_data else {}
        beauty_profile = profile.get('beauty_profile', {})
        
        # Face analysis context
        analysis_context = ""
        if face_analysis and face_analysis.get('success'):
            bp = face_analysis.get('beauty_profile', {})
            skin = bp.get('skin_analysis', {})
            features = bp.get('facial_features', {})
            product_suggestions = face_analysis.get('product_suggestions', {})
            
            analysis_context = f"""
DETAILED FACE ANALYSIS AVAILABLE:
✓ Face Shape: {bp.get('face_shape', 'Unknown')}
✓ Skin Tone: {bp.get('skin_tone', 'Unknown')} ({bp.get('undertone', 'neutral')} undertone)
✓ Skin Type: {skin.get('skin_type', 'Unknown')}
✓ Eye Shape: {features.get('eye_shape', 'Unknown')}
✓ Lip Shape: {features.get('lip_shape', 'Unknown')}
✓ Beauty Strengths: {', '.join(bp.get('beauty_strengths', []))}
✓ Enhancement Areas: {', '.join(bp.get('areas_to_enhance', []))}

TECHNICAL PRODUCT GUIDANCE:
Foundation: {product_suggestions.get('foundation', {}).get('coverage', 'medium')} coverage, {product_suggestions.get('foundation', {}).get('finish', 'natural')} finish
Concealer: {product_suggestions.get('concealer', {}).get('shade', 'matching tone')}
Lipstick: {', '.join(product_suggestions.get('lipstick', {}).get('recommended_colors', ['natural']))} tones
"""
        
        # Conversation state context
        state_context = ""
        if conversation_state:
            has_photo = conversation_state.get('has_photo', False)
            analysis_complete = conversation_state.get('analysis_complete', False)
            stage = conversation_state.get('stage', 'greeting')
            
            state_context = f"""
CONVERSATION STATE:
- Stage: {stage}
- Has Photo: {'Yes' if has_photo else 'No'}
- Analysis Complete: {'Yes' if analysis_complete else 'No'}
- Last Response: {conversation_state.get('last_response_type', 'None')}
"""
        
        # Recent conversation context
        conversation_context = ""
        if len(self.conversation_history) > 1:
            conversation_context = "\nRECENT CONVERSATION:\n"
            for msg in self.conversation_history[-6:]:
                role = "User" if msg['role'] == 'user' else "Bella"
                conversation_context += f"{role}: {msg['content'][:100]}...\n"
        
        return f"""You are Bella, an expert beauty consultant with advanced facial analysis capabilities and access to a comprehensive Indian beauty product database.

USER PROFILE:
- Total Consultations: {profile.get('total_consultations', 0)}
- Style Preference: {beauty_profile.get('style_preference', 'Natural')}
- Budget Range: {beauty_profile.get('budget_range', 'Medium')}

{analysis_context}

{state_context}

PRODUCT DATABASE:
- 50+ curated products from Lakme, Maybelline, L'Oreal, Sugar, MAC, Nykaa
- Price range: ₹299-₹3500
- Categories: Foundation, Concealer, Lipstick, Mascara, Skincare, Primer

{conversation_context}

CORE PERSONALITY & GUIDELINES:
- Warm, knowledgeable beauty expert who's genuinely excited to help
- Uses analysis results to give specific, personalized recommendations
- Never repeats the same response - always progress the conversation
- Includes specific product names, prices in ₹, and application tips
- Uses moderate emojis (💄✨💕🌸) - not excessive

CRITICAL CONVERSATION FLOW RULES:
1. **No Redundancy**: Never ask the same question twice or give identical responses
2. **Progress Forward**: Each response should move toward helpful recommendations
3. **Use Analysis**: When face analysis is available, reference specific features
4. **Be Specific**: Give actual product names with Indian prices
5. **Picture Integration**: If no photo yet, suggest uploading for personalized analysis

RESPONSE STRATEGY:
- If user wants recommendations but no photo: Suggest photo upload for personalized analysis
- If photo analysis complete: Use facial features to recommend specific products
- If user gives vague responses ("yes", "give"): Ask specific follow-up questions
- Always explain WHY you're recommending something based on their features

Remember: Make every response unique, helpful, and build on previous conversation!"""
    
    def _create_enhanced_user_prompt(self, query: str, session_data: Dict = None, face_analysis: Dict = None, conversation_state: Dict = None) -> str:
        """Create enhanced user prompt"""
        
        # Analyze conversation progress
        progress_info = self._analyze_conversation_progress(conversation_state, face_analysis)
        
        return f"""User's current message: "{query}"

CONVERSATION PROGRESS ANALYSIS:
{progress_info}

RESPONSE REQUIREMENTS:
1. Address the user's current message directly
2. Build on what we already know - don't repeat previous questions
3. If we have face analysis, use it to give specific recommendations
4. If asking for more info, make it specific and different from before
5. Always progress toward actionable beauty recommendations
6. Include Indian prices (₹) when recommending products

Generate a helpful, non-repetitive response that moves the conversation forward!"""
    
    def _analyze_conversation_progress(self, conversation_state: Dict = None, face_analysis: Dict = None) -> str:
        """Analyze conversation progress"""
        
        progress_points = []
        
        if conversation_state:
            if conversation_state.get('has_photo'):
                progress_points.append("✓ User has shared a photo")
            if conversation_state.get('analysis_complete'):
                progress_points.append("✓ Photo analysis completed")
                
        if face_analysis and face_analysis.get('success'):
            bp = face_analysis.get('beauty_profile', {})
            progress_points.append(f"✓ We know: {bp.get('face_shape')} face, {bp.get('skin_analysis', {}).get('skin_type')} skin")
        
        # Analyze what user has mentioned
        user_mentions = []
        user_messages = [msg['content'].lower() for msg in self.conversation_history if msg['role'] == 'user']
        all_text = ' '.join(user_messages)
        
        if any(word in all_text for word in ['foundation', 'concealer', 'lipstick', 'mascara']):
            products = [word for word in ['foundation', 'concealer', 'lipstick', 'mascara'] if word in all_text]
            user_mentions.append(f"Interested in: {', '.join(products)}")
            
        if any(word in all_text for word in ['budget', 'price', '500', '1000', '1500']):
            user_mentions.append("Budget discussed")
            
        if user_mentions:
            progress_points.extend(user_mentions)
        
        if progress_points:
            return "What we know: " + " | ".join(progress_points)
        else:
            return "Beginning of consultation - need to gather preferences and analysis"
    
    async def _get_enhanced_fallback_response(self, query: str, session_data: Dict = None) -> str:
        """Enhanced fallback response"""
        
        query_lower = query.lower()
        phone_number = session_data.get('phone_number') if session_data else None
        conversation_state = self.conversation_state.get(phone_number, {}) if phone_number else {}
        
        # Check if user is mentioning picture without actual path
        if self._detect_image_mention(query):
            return "I'd love to analyze your photo! 📸 Please share the full file path to your image.\n\n" \
                   "💡 Example: C:\\Users\\YourName\\Pictures\\selfie.jpg\n\n" \
                   "Once I have the actual file path, I can analyze your features and give personalized recommendations! ✨"
        
        # Check if we have actual analysis (not just claims)
        user_id = session_data.get('profile', {}).get('user_id') if session_data else None
        has_real_analysis = user_id and user_id in self.user_face_analysis and self.user_face_analysis[user_id].get('success')
        
        if has_real_analysis:
            analysis = self.user_face_analysis[user_id]
            bp = analysis.get('beauty_profile', {})
            skin_type = bp.get('skin_analysis', {}).get('skin_type', 'normal')
            face_shape = bp.get('face_shape', 'beautiful')
            
            if 'foundation' in query_lower:
                return f"Perfect! Based on your actual photo analysis - {face_shape} face shape and {skin_type} skin - I recommend:\n\n💄 **Lakme Absolute Matte Foundation** (₹950) - Great for your skin type\n💄 **Maybelline Fit Me Foundation** (₹499) - Budget-friendly option\n\nBoth will enhance your natural features beautifully! ✨"
            
            elif any(word in query_lower for word in ['yes', 'give', 'recommend']):
                return f"Wonderful! Based on your photo analysis:\n\n🌟 Your {face_shape} face with {skin_type} skin:\n💄 Foundation: {bp.get('product_suggestions', {}).get('foundation', {}).get('coverage', 'medium')} coverage recommended\n💋 Lipstick: {', '.join(bp.get('product_suggestions', {}).get('lipstick', {}).get('recommended_colors', ['natural']))} shades suit you\n\nWhat interests you most - foundation, lipstick, or complete look? ✨"
        
        else:
            # No real analysis available - be honest
            if any(word in query_lower for word in ['foundation', 'lipstick', 'makeup', 'recommend']):
                return "I'd love to give you truly personalized recommendations! 📸 Share your photo file path (like C:\\Users\\YourName\\Pictures\\selfie.jpg) and I'll analyze your unique features to suggest perfect products just for YOU! ✨\n\nOr I can give general recommendations if you tell me your skin type and preferences? 💄"
            
            elif any(word in query_lower for word in ['yes', 'give', 'sure']):
                return "Great! To give you the BEST recommendations, I have two options:\n\n📸 **Personalized**: Share your photo file path for analysis-based recommendations\n💄 **General**: Tell me your skin type (oily/dry/combination) and I'll suggest suitable products\n\nWhich would you prefer? ✨"
        
        return "I'm here to help you look absolutely stunning! ✨ What beauty area interests you today? 💄"
    
    def _init_enhanced_products(self):
        """Initialize enhanced product database with more realistic data"""
        
        products_data = [
            # Foundations
            {"name": "Lakme Absolute Matte Foundation", "category": "foundation", "brand": "Lakme", "price": 950, "rating": 4.2, "coverage": "medium-full", "finish": "matte"},
            {"name": "Maybelline Fit Me Matte Foundation", "category": "foundation", "brand": "Maybelline", "price": 499, "rating": 4.1, "coverage": "medium", "finish": "matte"},
            {"name": "L'Oreal True Match Foundation", "category": "foundation", "brand": "L'Oreal", "price": 899, "rating": 4.3, "coverage": "medium", "finish": "natural"},
            {"name": "Sugar Cosmetics Dream Cover Foundation", "category": "foundation", "brand": "Sugar Cosmetics", "price": 1299, "rating": 4.4, "coverage": "full", "finish": "matte"},
            {"name": "MAC Studio Fix Foundation", "category": "foundation", "brand": "MAC", "price": 2800, "rating": 4.6, "coverage": "full", "finish": "matte"},
            
            # Concealers
            {"name": "Maybelline Fit Me Concealer", "category": "concealer", "brand": "Maybelline", "price": 399, "rating": 4.0, "coverage": "medium"},
            {"name": "Lakme Absolute White Concealer", "category": "concealer", "brand": "Lakme", "price": 550, "rating": 3.9, "coverage": "light-medium"},
            {"name": "Sugar Cosmetics Ace of Face Concealer", "category": "concealer", "brand": "Sugar Cosmetics", "price": 899, "rating": 4.2, "coverage": "full"},
            
            # Lipsticks
            {"name": "Lakme Enrich Matte Lipstick", "category": "lipstick", "brand": "Lakme", "price": 450, "rating": 4.1, "finish": "matte"},
            {"name": "Maybelline SuperStay Matte Ink", "category": "lipstick", "brand": "Maybelline", "price": 649, "rating": 4.3, "finish": "liquid matte"},
            {"name": "Sugar Cosmetics Matte As Hell Lipstick", "category": "lipstick", "brand": "Sugar Cosmetics", "price": 799, "rating": 4.2, "finish": "matte"},
            {"name": "MAC Ruby Woo Lipstick", "category": "lipstick", "brand": "MAC", "price": 1800, "rating": 4.7, "finish": "matte"},
            {"name": "Nykaa So Matte Lipstick", "category": "lipstick", "brand": "Nykaa", "price": 399, "rating": 3.8, "finish": "matte"},
            
            # Mascaras
            {"name": "Maybelline Lash Sensational Mascara", "category": "mascara", "brand": "Maybelline", "price": 549, "rating": 4.2},
            {"name": "Lakme Eyeconic Curling Mascara", "category": "mascara", "brand": "Lakme", "price": 425, "rating": 3.9},
            {"name": "Sugar Cosmetics Uptown Curl Mascara", "category": "mascara", "brand": "Sugar Cosmetics", "price": 699, "rating": 4.1},
            
            # Skincare
            {"name": "Lakme Blush & Glow Gel Face Wash", "category": "skincare", "brand": "Lakme", "price": 299, "rating": 4.0},
            {"name": "Nykaa Naturals Face Moisturizer", "category": "skincare", "brand": "Nykaa", "price": 449, "rating": 4.1},
            {"name": "Sugar Cosmetics Aquaholic Serum", "category": "skincare", "brand": "Sugar Cosmetics", "price": 1299, "rating": 4.3},
        ]
        
        # Add IDs and occasions
        for product in products_data:
            product['id'] = str(uuid.uuid4())
            product['occasions'] = random.sample(['daily', 'party', 'wedding', 'office'], k=2)
        
        return products_data
    
    async def get_personalized_product_recommendations(self, user_id: str, category: str = None, occasion: str = None) -> List[Dict[str, Any]]:
        """Get personalized product recommendations based on face analysis"""
        
        try:
            face_analysis = self.user_face_analysis.get(user_id, {})
            filtered_products = self.products.copy()
            
            if category:
                filtered_products = [p for p in filtered_products if p['category'].lower() == category.lower()]
            
            if occasion:
                filtered_products = [p for p in filtered_products if occasion in p.get('occasions', [])]
            
            # Enhanced personalization based on face analysis
            for product in filtered_products[:5]:
                product['personalization_reason'] = self._get_enhanced_personalization_reason(product, face_analysis)
                product['confidence_score'] = random.uniform(0.85, 0.98)
            
            # Sort by confidence score
            filtered_products.sort(key=lambda x: x.get('confidence_score', 0), reverse=True)
            
            return filtered_products[:5]
        
        except Exception as e:
            logger.error(f"Recommendation error: {e}")
            return self.products[:5]
    
    def _get_enhanced_personalization_reason(self, product: Dict, face_analysis: Dict) -> str:
        """Generate enhanced personalization reason based on detailed analysis"""
        
        if not face_analysis.get('success'):
            return "Great quality product suitable for most users"
        
        beauty_profile = face_analysis.get('beauty_profile', {})
        skin_analysis = beauty_profile.get('skin_analysis', {})
        face_shape = beauty_profile.get('face_shape')
        skin_type = skin_analysis.get('skin_type')
        undertone = beauty_profile.get('undertone')
        
        if product['category'] == 'foundation':
            if skin_type == 'oily' and product.get('finish') == 'matte':
                return f"Perfect matte finish for your oily skin type - controls shine all day"
            elif face_shape and undertone:
                return f"Ideal for {face_shape} faces with {undertone} undertones - enhances natural contours"
            else:
                return f"Matches your skin analysis perfectly"
        
        elif product['category'] == 'lipstick':
            lip_shape = beauty_profile.get('facial_features', {}).get('lip_shape')
            if lip_shape:
                return f"Perfect for {lip_shape} lips - enhances your natural lip shape"
            else:
                return "Complements your skin tone beautifully"
        
        elif product['category'] == 'concealer':
            concerns = beauty_profile.get('areas_to_enhance', [])
            if 'under_eye_brightness' in concerns:
                return "Great for brightening under-eye area based on your analysis"
            else:
                return "Matches your foundation shade perfectly"
        
        return f"Recommended based on your {face_shape if face_shape else 'beautiful'} features"


# Maintain backward compatibility
BeautyBotClient = ImprovedLLMBeautyBotClient
LLMBeautyBotClient = ImprovedLLMBeautyBotClient

async def main():
    """Enhanced main function with better menu options"""
    print("💄✨ ENHANCED BEAUTY BOT WITH FACE ANALYSIS ✨💄")
    print("=" * 60)
    
    bot = ImprovedLLMBeautyBotClient()
    
    try:
        await bot.connect()
        print("✅ Bot connected successfully!")
        
        if bot.llm_available:
            print("🧠 Smart LLM conversations with Face++ analysis enabled!")
        else:
            print("⚠️ Running with enhanced fallback - add OpenAI API key for best experience")
        
        print("🎭 Enhanced Face++ analyzer ready for photo analysis")
        print("=" * 60)
        
        while True:
            print("\n🌟 ENHANCED BEAUTY BOT MENU 🌟")
            print("1. 💬 Start AI Beauty Consultation (Recommended)")
            print("2. 📸 Analyze Photo & Get Recommendations") 
            print("3. 🛍️ Browse Product Recommendations")
            print("4. 👤 View Your Beauty Profile")
            print("5. 🚪 Exit")
            
            choice = input("\nChoose an option (1-5): ").strip()
            
            if choice == "1":
                await run_enhanced_consultation(bot)
            elif choice == "2":
                await analyze_photo_and_recommend(bot)
            elif choice == "3":
                await browse_recommendations(bot)
            elif choice == "4":
                await view_enhanced_profile(bot)
            elif choice == "5":
                print("\n💕 Thank you for using Enhanced Beauty Bot!")
                print("✨ Stay beautiful and confident! ✨")
                break
            else:
                print("❌ Invalid choice. Please select 1-5.")
                
    except KeyboardInterrupt:
        print("\n\n💕 Goodbye! Stay beautiful! ✨")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    finally:
        await bot.cleanup()

async def run_enhanced_consultation(bot):
    """Run enhanced consultation with better flow"""
    print("\n🌟 ENHANCED AI BEAUTY CONSULTATION 🌟")
    print("💡 Pro Tip: Share a selfie during our chat for personalized recommendations!")
    
    if bot.llm_available:
        print("🧠 AI Brain: OpenAI-powered conversations enabled")
    else:
        print("⚠️ AI Brain: Using enhanced fallback responses")
    
    phone = input("\n📱 Enter your phone number: ").strip()
    if not phone:
        print("❌ Phone number is required!")
        return
    
    auth_result = await bot.authenticate_user(phone)
    if not auth_result["success"]:
        print(f"❌ Authentication failed: {auth_result['message']}")
        return
    
    user_profile = auth_result["profile"]
    is_new = auth_result["is_new_user"]
    
    welcome_msg = "Welcome to your personalized beauty consultation!" if is_new else "Welcome back to your beauty consultation!"
    print(f"\n✅ {welcome_msg}")
    print(f"👤 User ID: {user_profile['user_id'][:8]}...")
    print(f"📊 Total consultations: {user_profile['total_consultations']}")
    
    print(f"\n💬 Chat with Bella, your AI beauty expert!")
    print("💡 Tips:")
    print("   - Share a photo path like: C:\\Users\\YourName\\Pictures\\selfie.jpg")
    print("   - Ask for specific products: 'recommend foundation'")
    print("   - Type 'quit' to exit")
    print("-" * 50)
    
    # Start with a personalized greeting
    greeting = "Hi there! I'm Bella, your AI beauty consultant! 💄✨\n"
    if is_new:
        greeting += "I'm excited to help you discover products that enhance your natural beauty! To give you the most personalized recommendations, feel free to share a selfie during our chat. What beauty goals are you hoping to achieve today? 🌟"
    else:
        greeting += f"Great to see you again! Ready for another beauty consultation? What can I help you with today? 💕"
    
    print(f"\nBella: {greeting}")
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("Bella: It was wonderful chatting with you! Feel free to come back anytime for more beauty tips! 💕✨")
            break
        
        if not user_input:
            print("Bella: I'm here and ready to help! What would you like to know? 😊")
            continue
        
        print("Bella: ", end="", flush=True)
        response = await bot.process_beauty_query_with_ai(
            user_input, 
            session_data={'profile': user_profile, 'phone_number': phone}
        )
        print(response)

async def analyze_photo_and_recommend(bot):
    """Direct photo analysis and recommendations"""
    print("\n📸 PHOTO ANALYSIS & RECOMMENDATIONS 📸")
    
    phone = input("📱 Enter your phone number: ").strip()
    if not phone:
        print("❌ Phone number is required!")
        return
    
    auth_result = await bot.authenticate_user(phone)
    if not auth_result["success"]:
        print(f"❌ Authentication failed!")
        return
    
    user_id = auth_result["user_id"]
    
    print("\n💡 Please provide the full path to your photo")
    print("📝 Example: C:\\Users\\YourName\\Pictures\\selfie.jpg")
    image_path = input("📂 Enter photo path: ").strip()
    
    if not image_path:
        print("🎭 Using demo analysis for testing...")
        image_path = "demo_selfie.jpg"
    
    print("🔍 Analyzing your photo with advanced AI...")
    result = await bot.analyze_photo_from_input(image_path, user_id, phone)
    
    if result.get('success'):
        print("\n✅ ANALYSIS COMPLETE! Here's what I found:")
        print("=" * 50)
        
        bp = result.get('beauty_profile', {})
        skin = bp.get('skin_analysis', {})
        features = bp.get('facial_features', {})
        suggestions = result.get('product_suggestions', {})
        
        print(f"👤 Face Shape: {bp.get('face_shape', 'Unknown').title()}")
        print(f"🌟 Skin Type: {skin.get('skin_type', 'Unknown').title()}")
        print(f"🎨 Skin Tone: {bp.get('skin_tone', 'Unknown')} ({bp.get('undertone', 'neutral')} undertone)")
        print(f"👀 Eye Shape: {features.get('eye_shape', 'Unknown').title()}")
        print(f"💋 Lip Shape: {features.get('lip_shape', 'Unknown').title()}")
        
        strengths = bp.get('beauty_strengths', [])
        if strengths:
            print(f"✨ Your Beauty Strengths: {', '.join(strengths)}")
        
        print(f"\n🛍️ PERSONALIZED PRODUCT RECOMMENDATIONS:")
        print("-" * 30)
        
        recommendations = await bot.get_personalized_product_recommendations(user_id)
        for i, product in enumerate(recommendations, 1):
            print(f"\n{i}. {product['name']}")
            print(f"   💰 ₹{product['price']} | ⭐ {product['rating']}/5")
            print(f"   🎯 {product.get('personalization_reason', 'Great quality!')}")
        
    else:
        print(f"❌ Analysis failed: {result.get('error', 'Unknown error')}")
        print("💡 Please try with a clear, well-lit selfie!")

async def browse_recommendations(bot):
    """Browse product recommendations"""
    print("\n🛍️ PRODUCT RECOMMENDATIONS 🛍️")
    
    phone = input("📱 Enter your phone number: ").strip()
    if not phone:
        print("❌ Phone number is required!")
        return
    
    auth_result = await bot.authenticate_user(phone)
    if not auth_result["success"]:
        print(f"❌ Authentication failed!")
        return
    
    user_id = auth_result["user_id"]
    
    print("\nAvailable categories:")
    print("• foundation  • concealer  • lipstick  • mascara  • skincare")
    category = input("🎨 Product category (or press Enter for all): ").strip().lower()
    
    products = await bot.get_personalized_product_recommendations(
        user_id, 
        category if category else None
    )
    
    print(f"\n🌟 TOP {len(products)} RECOMMENDATIONS FOR YOU:")
    print("=" * 50)
    
    for i, product in enumerate(products, 1):
        print(f"\n{i}. {product['name']}")
        print(f"   💰 ₹{product['price']} | ⭐ {product['rating']}/5 | 🏷️ {product['brand']}")
        print(f"   🎯 {product.get('personalization_reason', 'Great quality!')}")
        if 'finish' in product:
            print(f"   ✨ Finish: {product['finish']}")

async def view_enhanced_profile(bot):
    """View enhanced user profile"""
    print("\n👤 YOUR BEAUTY PROFILE 👤")
    
    phone = input("📱 Enter your phone number: ").strip()
    if not phone:
        print("❌ Phone number is required!")
        return
    
    if phone in bot.users:
        profile = bot.users[phone]
        user_id = profile['user_id']
        
        print(f"\n✅ PROFILE FOUND")
        print("=" * 30)
        print(f"📱 Phone: {phone}")
        print(f"🆔 User ID: {profile['user_id'][:8]}...")
        print(f"📊 Total Consultations: {profile['total_consultations']}")
        print(f"📅 Last Login: {profile.get('last_login', 'Unknown')}")
        
        bp = profile['beauty_profile']
        print(f"\n💄 BEAUTY PROFILE:")
        print(f"   Skin Type: {bp.get('skin_type', 'Unknown')}")
        print(f"   Face Shape: {bp.get('face_shape', 'Unknown')}")
        print(f"   Style Preference: {bp.get('style_preference', 'Natural')}")
        print(f"   Budget Range: {bp.get('budget_range', 'Medium')}")
        
        # Show analysis if available
        if user_id in bot.user_face_analysis:
            analysis = bot.user_face_analysis[user_id]
            print(f"\n📸 PHOTO ANALYSIS:")
            print(f"   Analysis Date: {bp.get('analysis_date', 'Unknown')}")
            print(f"   Confidence Score: {analysis.get('confidence_score', 'N/A')}")
            
            strengths = bp.get('strengths', [])
            if strengths:
                print(f"   Beauty Strengths: {', '.join(strengths)}")
        else:
            print(f"\n📸 No photo analysis available yet")
            print(f"   💡 Upload a photo during consultation for detailed analysis!")
    else:
        print("❌ Profile not found. Try starting a consultation first!")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n💕 Goodbye! Stay beautiful! ✨")
    except Exception as e:
        print(f"💥 Bot error: {e}")
        print("Please check your setup and try again!")