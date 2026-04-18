"""
AI Image Generation and Analysis Services
Integrates: Google Vision, Stability AI, DALL-E
"""

import os
import requests
from django.conf import settings
from typing import Dict, List, Optional
import base64
from io import BytesIO
from PIL import Image
import json


class GoogleVisionAnalyzer:
    """Analyze images using Google Cloud Vision API"""
    
    def __init__(self):
        self.api_key = settings.GOOGLE_VISION_API_KEY
        self.base_url = "https://vision.googleapis.com/v1"
    
    def analyze_jewelry_image(self, image_url: str) -> Dict:
        """
        Analyze jewelry image and extract metadata
        
        Returns:
            Dict with labels, colors, objects, text
        """
        endpoint = f"{self.base_url}/images:annotate"
        
        payload = {
            "requests": [
                {
                    "image": {"source": {"imageUri": image_url}},
                    "features": [
                        {"type": "LABEL_DETECTION", "maxResults": 10},
                        {"type": "IMAGE_PROPERTIES"},
                        {"type": "OBJECT_LOCALIZATION"},
                        {"type": "TEXT_DETECTION"}
                    ]
                }
            ]
        }
        
        try:
            response = requests.post(
                f"{endpoint}?key={self.api_key}",
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            
            result = data['responses'][0] if data.get('responses') else {}
            
            # Extract labels (categories)
            labels = [label['description'] for label in result.get('labelAnnotations', [])[:10]]
            
            # Extract dominant colors
            colors = []
            if 'imagePropertiesAnnotation' in result:
                for color_info in result['imagePropertiesAnnotation']['dominantColors']['colors'][:5]:
                    color = color_info['color']
                    colors.append({
                        'rgb': f"rgb({int(color.get('red', 0))}, {int(color.get('green', 0))}, {int(color.get('blue', 0))})",
                        'score': color_info['score']
                    })
            
            # Extract objects
            objects = [obj['name'] for obj in result.get('localizedObjectAnnotations', [])[:5]]
            
            # Extract text
            text = result.get('textAnnotations', [{}])[0].get('description', '').strip()
            
            return {
                'labels': labels,
                'colors': colors,
                'objects': objects,
                'text': text,
                'success': True
            }
        except Exception as e:
            print(f"Google Vision Error: {e}")
            return {'success': False, 'error': str(e)}
    
    def auto_tag_product(self, image_url: str) -> Dict:
        """Auto-generate tags for product based on image analysis"""
        analysis = self.analyze_jewelry_image(image_url)
        
        if not analysis.get('success'):
            return analysis
        
        # Map labels to product attributes
        jewelry_keywords = {
            'ring': 'ring',
            'necklace': 'necklace',
            'bracelet': 'bracelet',
            'earring': 'earring',
            'pendant': 'pendant',
            'chain': 'chain',
            'bangle': 'bangle'
        }
        
        style_keywords = {
            'modern': 'modern',
            'vintage': 'vintage',
            'classic': 'classic',
            'luxury': 'luxury',
            'minimalist': 'minimalist',
            'bohemian': 'bohemian'
        }
        
        color_keywords = {
            'gold': 'yellow',
            'yellow': 'yellow',
            'white': 'white',
            'rose': 'rose',
            'pink': 'rose',
            'silver': 'white'
        }
        
        # Detect category
        category = None
        for label in analysis.get('labels', []):
            label_lower = label.lower()
            for keyword, cat in jewelry_keywords.items():
                if keyword in label_lower:
                    category = cat
                    break
            if category:
                break
        
        # Detect style
        style = 'classic'
        for label in analysis.get('labels', []):
            label_lower = label.lower()
            for keyword, sty in style_keywords.items():
                if keyword in label_lower:
                    style = sty
                    break
        
        # Detect color
        gold_color = 'yellow'
        for label in analysis.get('labels', []):
            label_lower = label.lower()
            for keyword, col in color_keywords.items():
                if keyword in label_lower:
                    gold_color = col
                    break
        
        # Generate tags
        tags = list(set(analysis.get('labels', [])[:8]))
        
        return {
            'category': category,
            'style': style,
            'gold_color': gold_color,
            'tags': tags,
            'ai_tags': ', '.join(tags),
            'colors': analysis.get('colors', []),
            'success': True
        }


class StabilityAIGenerator:
    """Generate images using Stability AI (Stable Diffusion)"""
    
    def __init__(self):
        self.api_key = settings.STABILITY_API_KEY if hasattr(settings, 'STABILITY_API_KEY') else None
        self.base_url = "https://api.stability.ai/v1"
    
    def generate_jewelry_image(self, prompt: str, style_preset: str = "photographic") -> Optional[Dict]:
        """Generate high-quality jewelry images"""
        if not self.api_key:
            return {'success': False, 'error': 'API key not configured'}
        
        endpoint = f"{self.base_url}/generation/stable-diffusion-xl-1024-v1-0/text-to-image"
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        enhanced_prompt = f"professional jewelry photography, {prompt}, studio lighting, white background, high detail, 4k, product shot"
        
        payload = {
            "text_prompts": [
                {"text": enhanced_prompt, "weight": 1},
                {"text": "blurry, low quality, distorted, amateur", "weight": -1}
            ],
            "cfg_scale": 7,
            "height": 1024,
            "width": 1024,
            "samples": 1,
            "steps": 30,
            "style_preset": style_preset
        }
        
        try:
            response = requests.post(endpoint, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            
            if data.get('artifacts'):
                image_data = data['artifacts'][0]['base64']
                return {
                    'image_base64': image_data,
                    'success': True,
                    'prompt': prompt
                }
        except Exception as e:
            print(f"Stability AI Error: {e}")
            return {'success': False, 'error': str(e)}
        
        return None


class ImageSimilarityEngine:
    """Find similar products using image embeddings"""
    
    def __init__(self):
        self.model = None
    
    def generate_embedding(self, image_url: str) -> Optional[List[float]]:
        """Generate image embedding vector"""
        # This would use a pre-trained model like CLIP or ResNet
        # For now, returning placeholder
        # In production, you'd use: transformers, torch, clip
        return None
    
    def find_similar_products(self, product_id: str, limit: int = 4) -> List:
        """Find visually similar products"""
        from store.models import Product
        
        try:
            target = Product.objects.get(id=product_id)
            
            # Fallback to category-based similarity
            similar = Product.objects.filter(
                is_active=True,
                category=target.category
            ).exclude(id=product_id)[:limit]
            
            return list(similar)
        except Exception as e:
            print(f"Similarity search error: {e}")
            return []
