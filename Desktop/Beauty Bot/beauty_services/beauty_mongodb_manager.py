import uuid
import random
from typing import Dict, Any, List

class BeautyMongoDB:
    def __init__(self):
        self.products = self._generate_sample_products()
        print("🎭 Mock MongoDB initialized")
    
    def connect(self) -> bool:
        return True
    
    def close(self):
        pass
    
    def _generate_sample_products(self) -> List[Dict[str, Any]]:
        brands = ['Lakme', 'Maybelline', 'Nykaa', 'Sugar Cosmetics']
        categories = ['foundation', 'lipstick', 'mascara', 'skincare']
        
        products = []
        for i in range(20):
            product = {
                '_id': str(uuid.uuid4()),
                'name': f"{random.choice(brands)} {random.choice(['HD', 'Matte', 'Pro'])} {random.choice(['Foundation', 'Lipstick'])}",
                'category': random.choice(categories),
                'brand': random.choice(brands),
                'price': random.randint(299, 1999),
                'rating': round(random.uniform(3.5, 5.0), 1),
                'suitable_for': random.choice(['all', 'oily', 'dry']),
                'occasions': ['daily', 'party']
            }
            products.append(product)
        
        return products
