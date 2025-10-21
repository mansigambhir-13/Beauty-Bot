#!/usr/bin/env python3
"""
Face++ API Integration for Beauty Bot
Real face analysis for personalized beauty recommendations
"""

import os
import json
import base64
import asyncio
from typing import Dict, Any, Optional, List
import logging

# Try to import aiohttp for Face++ API calls
try:
    import aiohttp
    AIOHTTP_AVAILABLE = True
except ImportError:
    AIOHTTP_AVAILABLE = False
    print("⚠️ aiohttp not installed. Face++ will use mock mode. Install with: pip install aiohttp")

logger = logging.getLogger(__name__)

class FacePPAnalyzer:
    """Face++ API integration for facial analysis"""
    
    def __init__(self):
        """Initialize Face++ analyzer"""
        self.api_key = os.getenv('FACEPP_API_KEY')
        self.api_secret = os.getenv('FACEPP_API_SECRET')
        self.base_url = "https://api-us.faceplusplus.com/facepp/v3"
        
        self.available = bool(self.api_key and self.api_secret and AIOHTTP_AVAILABLE)
        
        if self.available:
            print("✅ Face++ analyzer configured with real API")
        else:
            print("⚠️ Face++ API not fully configured - using mock analysis")
            if not self.api_key:
                print("   Missing: FACEPP_API_KEY in .env")
            if not self.api_secret:
                print("   Missing: FACEPP_API_SECRET in .env") 
            if not AIOHTTP_AVAILABLE:
                print("   Missing: aiohttp library (pip install aiohttp)")
    
    async def analyze_face(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze face using Face++ API or mock analysis
        Returns comprehensive facial analysis data
        """
        
        if not self.available:
            return await self._mock_analysis(image_path)
        
        try:
            # Check if path exists for local files
            if not image_path.startswith('http') and not os.path.exists(image_path):
                print(f"⚠️ Photo not found at: {image_path}")
                return await self._mock_analysis(image_path, error="Photo file not found")
            
            # Prepare image data
            image_data = await self._prepare_image_data(image_path)
            
            # Call Face++ API
            analysis_result = await self._call_facepp_api(image_data)
            
            if analysis_result.get('faces'):
                # Process and enhance the analysis
                enhanced_result = self._process_analysis_result(analysis_result)
                return enhanced_result
            else:
                logger.warning("No faces detected in image")
                return {
                    'success': False,
                    'error': 'No faces detected in the image',
                    'recommendations': 'Please make sure your photo shows your face clearly'
                }
        
        except Exception as e:
            logger.error(f"Face++ analysis error: {e}")
            return await self._mock_analysis(image_path, error=str(e))
    
    async def _prepare_image_data(self, image_path: str) -> Dict[str, Any]:
        """Prepare image data for Face++ API"""
        
        if image_path.startswith('http'):
            # Use image URL
            return {'image_url': image_path}
        else:
            # Read and encode local file
            try:
                with open(image_path, 'rb') as f:
                    image_data = f.read()
                
                # Convert to base64
                image_base64 = base64.b64encode(image_data).decode('utf-8')
                
                return {'image_base64': image_base64}
            
            except Exception as e:
                logger.error(f"Error reading image file: {e}")
                raise
    
    async def _call_facepp_api(self, image_data: Dict[str, Any]) -> Dict[str, Any]:
        """Call Face++ API with comprehensive attribute analysis"""
        
        # Define attributes to analyze
        attributes = [
            'age', 'gender', 'emotion', 'beauty', 'skin_status',
            'face_shape', 'eye_status', 'eyebrow', 'lip', 'nose'
        ]
        
        # Prepare API request data
        api_data = {
            'api_key': self.api_key,
            'api_secret': self.api_secret,
            'return_attributes': ','.join(attributes)
        }
        
        # Add image data
        api_data.update(image_data)
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/detect",
                data=api_data,
                timeout=aiohttp.ClientTimeout(total=30)
            ) as response:
                
                if response.status == 200:
                    result = await response.json()
                    return result
                else:
                    error_text = await response.text()
                    raise Exception(f"Face++ API error {response.status}: {error_text}")
    
    def _process_analysis_result(self, raw_result: Dict[str, Any]) -> Dict[str, Any]:
        """Process Face++ result into beauty-focused analysis"""
        
        if not raw_result.get('faces'):
            return {'success': False, 'error': 'No faces detected'}
        
        face_data = raw_result['faces'][0]  # Use first detected face
        attributes = face_data.get('attributes', {})
        
        # Extract and process key information
        analysis = {
            'success': True,
            'raw_data': face_data,
            'beauty_profile': self._create_beauty_profile(attributes),
            'recommendations': self._generate_face_recommendations(attributes),
            'product_suggestions': self._suggest_product_categories(attributes)
        }
        
        return analysis
    
    def _create_beauty_profile(self, attributes: Dict[str, Any]) -> Dict[str, Any]:
        """Create comprehensive beauty profile from Face++ data"""
        
        profile = {
            'age_range': self._get_age_group(attributes.get('age', {}).get('value', 25)),
            'gender': attributes.get('gender', {}).get('value', 'Female'),
            'face_shape': attributes.get('face_shape', {}).get('value', 'oval'),
            'skin_analysis': self._analyze_skin_condition(attributes.get('skin_status', {})),
            'facial_features': self._analyze_facial_features(attributes),
            'beauty_strengths': self._identify_beauty_strengths(attributes),
            'areas_to_enhance': self._identify_enhancement_areas(attributes)
        }
        
        return profile
    
    def _analyze_skin_condition(self, skin_status: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze skin condition from Face++ data"""
        
        return {
            'overall_health': self._categorize_score(skin_status.get('health', 75)),
            'acne_level': self._categorize_score(100 - skin_status.get('acne', 20)),
            'dark_circles': self._categorize_score(100 - skin_status.get('dark_circle', 25)),
            'skin_tone_evenness': self._categorize_score(100 - skin_status.get('stain', 15)),
            'recommended_routine': self._recommend_skincare_routine(skin_status)
        }
    
    def _analyze_facial_features(self, attributes: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze facial features for makeup recommendations"""
        
        return {
            'eye_shape': 'almond',  # Simplified
            'eyebrow_shape': attributes.get('eyebrow', {}).get('shape', 'natural'),
            'lip_thickness': attributes.get('lip', {}).get('thickness', 'medium'),
            'face_symmetry': 'balanced'
        }
    
    def _generate_face_recommendations(self, attributes: Dict[str, Any]) -> List[str]:
        """Generate specific beauty recommendations based on analysis"""
        
        recommendations = []
        
        # Face shape recommendations
        face_shape = attributes.get('face_shape', {}).get('value', 'oval')
        shape_tips = {
            'round': "Contour the sides of your face to add definition",
            'square': "Soften angles with blush on the apples of cheeks",
            'heart': "Focus on balancing with lip color and lower face highlighting",
            'oval': "You can experiment with most makeup styles!"
        }
        recommendations.append(shape_tips.get(face_shape, "Enhance your natural features"))
        
        # Skin-based recommendations
        skin_status = attributes.get('skin_status', {})
        if skin_status.get('acne', 0) > 30:
            recommendations.append("Use non-comedogenic, oil-free products")
        
        if skin_status.get('dark_circle', 0) > 40:
            recommendations.append("Consider color-correcting concealer and eye cream")
        
        return recommendations
    
    def _suggest_product_categories(self, attributes: Dict[str, Any]) -> List[str]:
        """Suggest product categories based on analysis"""
        
        categories = ['foundation']  # Always suggest foundation
        
        skin_status = attributes.get('skin_status', {})
        
        # Skincare suggestions
        if skin_status.get('health', 75) < 70:
            categories.extend(['skincare'])
        
        # Makeup suggestions
        if skin_status.get('dark_circle', 0) > 30:
            categories.append('concealer')
        
        categories.extend(['lipstick', 'mascara'])
        
        return list(set(categories))  # Remove duplicates
    
    def _categorize_score(self, score: float) -> str:
        """Categorize numeric scores into descriptive levels"""
        if score >= 80:
            return 'excellent'
        elif score >= 65:
            return 'good'
        elif score >= 50:
            return 'fair'
        else:
            return 'needs_attention'
    
    def _get_age_group(self, age: int) -> str:
        """Categorize age into beauty-relevant groups"""
        if age < 18:
            return 'teen'
        elif age < 25:
            return 'young_adult'
        elif age < 35:
            return 'adult'
        else:
            return 'mature'
    
    def _recommend_skincare_routine(self, skin_status: Dict[str, Any]) -> List[str]:
        """Recommend skincare routine based on skin analysis"""
        routine = ['gentle_cleanser', 'moisturizer', 'sunscreen']
        
        if skin_status.get('acne', 0) > 25:
            routine.insert(1, 'salicylic_acid_treatment')
        
        if skin_status.get('dark_circle', 0) > 30:
            routine.append('eye_cream')
        
        return routine
    
    def _identify_beauty_strengths(self, attributes: Dict[str, Any]) -> List[str]:
        """Identify natural beauty strengths to highlight"""
        strengths = []
        
        beauty_score = attributes.get('beauty', {}).get('female_score', 75)
        if beauty_score > 80:
            strengths.append('naturally_beautiful_features')
        
        strengths.append('expressive_eyes')
        
        return strengths or ['unique_natural_beauty']
    
    def _identify_enhancement_areas(self, attributes: Dict[str, Any]) -> List[str]:
        """Identify areas that could benefit from enhancement"""
        areas = []
        
        skin_status = attributes.get('skin_status', {})
        
        if skin_status.get('acne', 0) > 30:
            areas.append('skin_clarity')
        
        if skin_status.get('dark_circle', 0) > 40:
            areas.append('under_eye_area')
        
        return areas or ['natural_enhancement']
    
    async def _mock_analysis(self, image_path: str, error: str = None) -> Dict[str, Any]:
        """Provide mock analysis when Face++ is not available"""
        
        # Simulate some processing time
        await asyncio.sleep(1)
        
        import random
        
        mock_result = {
            'success': True,
            'mock_mode': True,
            'message': error or 'Using demo analysis (Face++ API not configured)',
            'beauty_profile': {
                'age_range': 'young_adult',
                'gender': 'Female',
                'face_shape': random.choice(['oval', 'round', 'square', 'heart']),
                'skin_analysis': {
                    'overall_health': random.choice(['excellent', 'good', 'fair']),
                    'acne_level': random.choice(['excellent', 'good', 'fair']),
                    'dark_circles': random.choice(['good', 'fair', 'needs_attention']),
                    'skin_tone_evenness': 'good',
                    'recommended_routine': ['gentle_cleanser', 'moisturizer', 'sunscreen']
                },
                'facial_features': {
                    'eye_shape': 'almond',
                    'eyebrow_shape': 'natural',
                    'lip_thickness': 'medium',
                    'face_symmetry': 'balanced'
                },
                'beauty_strengths': ['expressive_eyes', 'balanced_features'],
                'areas_to_enhance': random.sample(['under_eye_area', 'skin_texture'], k=1)
            },
            'recommendations': [
                f"Your {random.choice(['oval', 'round', 'heart'])} face shape is beautiful!",
                "Consider using products that enhance your natural glow",
                "A good skincare routine will boost your confidence"
            ],
            'product_suggestions': ['foundation', 'concealer', 'mascara', 'skincare']
        }
        
        return mock_result