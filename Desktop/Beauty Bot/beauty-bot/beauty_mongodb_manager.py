#!/usr/bin/env python3
"""
Beauty Bot MongoDB Manager
Database management for beauty consultation system
"""

import os
import uuid
import random
from typing import Dict, Any, List, Optional
from datetime import datetime

class BeautyMongoDB:
    """MongoDB manager for Beauty Bot"""
    
    def __init__(self):
        """Initialize MongoDB manager"""
        self.connected = False
        # In-memory storage when MongoDB is not available
        self.users = {}
        self.consultations = {}
        self.products = self._generate_sample_products()
        
    def connect(self) -> bool:
        """Connect to MongoDB"""
        try:
            # Try to import and connect to MongoDB
            # If it fails, use in-memory storage
            mongodb_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017')
            
            # Simulate connection attempt
            # In production, this would be:
            # self.client = pymongo.MongoClient(mongodb_uri)
            # self.db = self.client[os.getenv('MONGODB_DATABASE', 'beauty_bot')]
            
            print("⚠️ Using in-memory database (MongoDB not configured)")
            self.connected = True
            return True
            
        except Exception as e:
            print(f"⚠️ Database connection failed, using in-memory storage: {e}")
            self.connected = True
            return True
    
    def close(self):
        """Close database connection"""
        self.connected = False
        
    def _generate_sample_products(self) -> List[Dict[str, Any]]:
        """Generate sample beauty products"""
        products = []
        categories = ['foundation', 'lipstick', 'mascara', 'blush', 'eyeshadow', 'skincare']
        brands = ['Lakme', 'Maybelline', 'L\'Oreal', 'Nykaa', 'Sugar Cosmetics', 'Colorbar']
        
        for i in range(50):
            product = {
                '_id': str(uuid.uuid4()),
                'name': f"{random.choice(brands)} {random.choice(['Pro', 'HD', 'Matte', 'Glossy'])} {random.choice(['Foundation', 'Lipstick', 'Mascara', 'Blush'])}",
                'category': random.choice(categories),
                'brand': random.choice(brands),
                'price': random.randint(299, 2999),
                'rating': round(random.uniform(3.5, 5.0), 1),
                'suitable_for': random.choice(['all', 'oily', 'dry', 'combination', 'sensitive']),
                'occasions': random.sample(['daily', 'party', 'wedding', 'professional'], k=2),
                'description': f"Premium quality {random.choice(['long-lasting', 'waterproof', 'matte finish', 'hydrating'])} formula"
            }
            products.append(product)
        
        return products