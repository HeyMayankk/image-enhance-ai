"""
Simplified AI Room Analyzer Module for faster startup
"""

from PIL import Image
import cv2
import numpy as np
from typing import Dict, List, Any

class RoomAnalyzer:
    def __init__(self):
        """Initialize room analyzer with basic CV capabilities"""
        print("✅ Room Analyzer initialized (using basic Computer Vision)")
        print("ℹ️  AI models can be loaded on-demand for faster startup")
        
        # Models loaded on demand
        self.blip_processor = None
        self.blip_model = None
        self.device = "cpu"
    
    def _load_ai_models(self):
        """Load AI models only when needed"""
        if self.blip_model is None:
            print("🔄 Loading AI model (first use only)...")
            try:
                from transformers import BlipProcessor, BlipForConditionalGeneration
                import torch
                
                self.blip_processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
                self.blip_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
                self.device = "cuda" if torch.cuda.is_available() else "cpu"
                self.blip_model.to(self.device)
                print("✅ AI model loaded successfully!")
            except Exception as e:
                print(f"⚠️ AI model not available: {e}")
    
    def analyze_room(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze a room image and return comprehensive analysis
        """
        print(f"🔍 Analyzing image: {image_path}")
        
        # Load image
        image = Image.open(image_path).convert('RGB')
        
        # Get image properties
        width, height = image.size
        
        analysis = {
            'image_properties': {
                'width': width,
                'height': height,
                'aspect_ratio': round(width / height, 2)
            },
            'description': self._generate_description(image),
            'detected_objects': self._detect_objects(image),
            'room_type': self._identify_room_type(image),
            'quality_assessment': self._assess_quality(image_path),
            'color_analysis': self._analyze_colors(image_path)
        }
        
        return analysis
    
    def _generate_description(self, image: Image.Image) -> str:
        """Generate natural language description of the room"""
        # Try to use AI model
        self._load_ai_models()
        
        if self.blip_model and self.blip_processor:
            try:
                import torch
                inputs = self.blip_processor(image, return_tensors="pt").to(self.device)
                out = self.blip_model.generate(**inputs, max_new_tokens=50)
                description = self.blip_processor.decode(out[0], skip_special_tokens=True)
                return description
            except Exception as e:
                print(f"Description generation error: {e}")
        
        # Fallback to basic description
        return "An interior room space"
    
    def _detect_objects(self, image: Image.Image) -> List[Dict[str, Any]]:
        """Detect objects in the room (simplified version)"""
        # For faster startup, return empty list
        # Full object detection can be added later
        return []
    
    def _identify_room_type(self, image: Image.Image) -> str:
        """Identify the type of room (bedroom, living room, etc.)"""
        # Use the description to infer room type
        description = self._generate_description(image).lower()
        
        room_keywords = {
            'bedroom': ['bed', 'bedroom', 'pillow', 'mattress'],
            'living room': ['sofa', 'couch', 'living room', 'television', 'tv'],
            'kitchen': ['kitchen', 'stove', 'refrigerator', 'sink', 'oven'],
            'bathroom': ['bathroom', 'toilet', 'shower', 'bathtub', 'sink'],
            'dining room': ['dining', 'table', 'chair', 'dining room'],
            'office': ['desk', 'office', 'computer', 'chair'],
        }
        
        for room_type, keywords in room_keywords.items():
            if any(keyword in description for keyword in keywords):
                return room_type
        
        return 'general room'
    
    def _assess_quality(self, image_path: str) -> Dict[str, Any]:
        """Assess image quality (brightness, blur, etc.)"""
        img = cv2.imread(image_path)
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Calculate brightness
        brightness = np.mean(gray)
        
        # Calculate blur using Laplacian variance
        blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Calculate contrast
        contrast = gray.std()
        
        return {
            'brightness': round(brightness, 2),
            'brightness_level': 'good' if 80 <= brightness <= 180 else 'needs adjustment',
            'sharpness': round(blur_score, 2),
            'sharpness_level': 'sharp' if blur_score > 100 else 'blurry',
            'contrast': round(contrast, 2),
            'contrast_level': 'good' if contrast > 40 else 'low'
        }
    
    def _analyze_colors(self, image_path: str) -> Dict[str, Any]:
        """Analyze dominant colors in the image"""
        img = cv2.imread(image_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Reshape image to be a list of pixels
        pixels = img.reshape(-1, 3)
        
        # Calculate dominant color
        dominant_color = np.median(pixels, axis=0).astype(int)
        
        # Calculate average brightness
        avg_brightness = np.mean(pixels)
        
        return {
            'dominant_color_rgb': dominant_color.tolist(),
            'average_brightness': round(avg_brightness, 2),
            'color_palette': 'warm' if dominant_color[0] > dominant_color[2] else 'cool'
        }
    
    def get_suggestions(self, image_path: str, analysis: Dict[str, Any]) -> List[str]:
        """Generate suggestions for room improvement"""
        suggestions = []
        
        # Quality-based suggestions
        quality = analysis.get('quality_assessment', {})
        
        if quality.get('brightness_level') == 'needs adjustment':
            brightness = quality.get('brightness', 128)
            if brightness < 80:
                suggestions.append("💡 Increase brightness - Add more lighting or open curtains for better illumination")
            else:
                suggestions.append("🌙 Reduce brightness - The image appears overexposed, adjust lighting")
        
        if quality.get('sharpness_level') == 'blurry':
            suggestions.append("📷 Improve image sharpness - Use a tripod or increase shutter speed for clearer photos")
        
        if quality.get('contrast_level') == 'low':
            suggestions.append("🎨 Enhance contrast - Adjust camera settings or add varied lighting for more depth")
        
        # Room-specific suggestions
        room_type = analysis.get('room_type', 'general room')
        
        if 'bedroom' in room_type:
            suggestions.append("🛏️ Stage the bed with neat linens and decorative pillows")
            suggestions.append("🪴 Add plants or artwork to make the space more inviting")
        elif 'living room' in room_type:
            suggestions.append("🛋️ Arrange furniture to create an open, welcoming space")
            suggestions.append("📺 Ensure electronics are neat and cables are hidden")
        elif 'kitchen' in room_type:
            suggestions.append("🧹 Clear countertops of clutter for a clean, spacious look")
            suggestions.append("✨ Ensure all surfaces are clean and reflective")
        
        # General real estate suggestions
        suggestions.append("🧽 Declutter the space - Remove personal items and excess furniture")
        suggestions.append("🪟 Maximize natural light - Open blinds and turn on all lights")
        suggestions.append("📐 Use wide-angle lens for better space representation")
        
        # Object-based suggestions
        detected_objects = analysis.get('detected_objects', [])
        if len(detected_objects) < 3:
            suggestions.append("🎯 Add focal points - Consider adding decorative elements")
        
        return suggestions[:8]  # Return top 8 suggestions
