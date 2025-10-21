import asyncio
import random
from typing import Dict, Any

class FacePPAnalyzer:
    def __init__(self):
        print("🎭 Mock Face++ analyzer initialized (no API keys)")
    
    async def analyze_face(self, image_path: str) -> Dict[str, Any]:
        await asyncio.sleep(1)
        return {
            'success': True,
            'mock_mode': True,
            'beauty_profile': {
                'face_shape': random.choice(['oval', 'round', 'square', 'heart']),
                'skin_analysis': {'overall_health': 'good'},
                'beauty_strengths': ['natural_beauty'],
                'areas_to_enhance': []
            },
            'recommendations': ["You have beautiful features!"],
            'product_suggestions': ['foundation', 'lipstick']
        }
