"""
Image Enhancement Module
Enhances room photos using various techniques for real estate photography
"""

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from typing import Tuple

class ImageEnhancer:
    def __init__(self):
        """Initialize image enhancer"""
        print("✅ Image Enhancer initialized")
    
    def enhance_image(self, input_path: str, output_path: str, enhancement_type: str = 'auto'):
        """
        Enhance image based on type
        
        Args:
            input_path: Path to input image
            output_path: Path to save enhanced image
            enhancement_type: Type of enhancement ('auto', 'brightness', 'professional', 'hdr')
        """
        print(f"✨ Enhancing image with type: {enhancement_type}")
        
        if enhancement_type == 'auto':
            self._auto_enhance(input_path, output_path)
        elif enhancement_type == 'brightness':
            self._enhance_brightness(input_path, output_path)
        elif enhancement_type == 'professional':
            self._professional_enhance(input_path, output_path)
        elif enhancement_type == 'hdr':
            self._hdr_effect(input_path, output_path)
        else:
            self._auto_enhance(input_path, output_path)
    
    def _auto_enhance(self, input_path: str, output_path: str):
        """Automatically enhance the image with best practices"""
        # Read image
        img = cv2.imread(input_path)
        
        # Apply multiple enhancements
        enhanced = self._adjust_brightness_contrast(img)
        enhanced = self._sharpen_image(enhanced)
        enhanced = self._enhance_colors(enhanced)
        enhanced = self._denoise(enhanced)
        
        # Save
        cv2.imwrite(output_path, enhanced)
    
    def _enhance_brightness(self, input_path: str, output_path: str):
        """Enhance brightness and exposure"""
        img = Image.open(input_path)
        
        # Analyze current brightness
        np_img = np.array(img.convert('L'))
        avg_brightness = np.mean(np_img)
        
        # Adjust based on current brightness
        if avg_brightness < 100:
            factor = 1.5
        elif avg_brightness > 180:
            factor = 0.8
        else:
            factor = 1.2
        
        enhancer = ImageEnhance.Brightness(img)
        img_bright = enhancer.enhance(factor)
        
        # Also enhance contrast slightly
        enhancer = ImageEnhance.Contrast(img_bright)
        img_enhanced = enhancer.enhance(1.1)
        
        img_enhanced.save(output_path, quality=95)
    
    def _professional_enhance(self, input_path: str, output_path: str):
        """Professional real estate photo enhancement"""
        img = cv2.imread(input_path)
        
        # Step 1: White balance correction
        enhanced = self._auto_white_balance(img)
        
        # Step 2: Brightness and contrast optimization
        enhanced = self._adjust_brightness_contrast(enhanced)
        
        # Step 3: Color enhancement
        enhanced = self._enhance_colors(enhanced)
        
        # Step 4: Sharpening
        enhanced = self._sharpen_image(enhanced)
        
        # Step 5: Vibrance boost
        enhanced = self._boost_vibrance(enhanced)
        
        # Step 6: Vignette removal / lightening
        enhanced = self._remove_vignette(enhanced)
        
        # Step 7: Noise reduction
        enhanced = self._denoise(enhanced)
        
        cv2.imwrite(output_path, enhanced, [cv2.IMWRITE_JPEG_QUALITY, 95])
    
    def _hdr_effect(self, input_path: str, output_path: str):
        """Create HDR-like effect for dramatic room photos"""
        img = cv2.imread(input_path)
        
        # Convert to float32
        img_float = img.astype(np.float32) / 255.0
        
        # Apply tone mapping
        hdr = cv2.createTonemapDrago(gamma=0.9, saturation=1.2)
        enhanced = hdr.process(img_float)
        
        # Convert back to uint8
        enhanced = np.clip(enhanced * 255, 0, 255).astype(np.uint8)
        
        # Enhance details
        enhanced = self._detail_enhance(enhanced)
        
        cv2.imwrite(output_path, enhanced)
    
    def _adjust_brightness_contrast(self, img: np.ndarray) -> np.ndarray:
        """Automatically adjust brightness and contrast"""
        # Calculate histogram
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        
        # Calculate cumulative distribution
        hist_norm = hist.ravel() / hist.sum()
        cumsum = hist_norm.cumsum()
        
        # Find 2nd and 98th percentile
        low_val = np.searchsorted(cumsum, 0.02)
        high_val = np.searchsorted(cumsum, 0.98)
        
        # Stretch histogram
        if high_val > low_val:
            lut = np.zeros(256, dtype=np.uint8)
            for i in range(256):
                if i < low_val:
                    lut[i] = 0
                elif i > high_val:
                    lut[i] = 255
                else:
                    lut[i] = int(255 * (i - low_val) / (high_val - low_val))
            
            enhanced = cv2.LUT(img, lut)
            return enhanced
        
        return img
    
    def _sharpen_image(self, img: np.ndarray) -> np.ndarray:
        """Sharpen the image"""
        kernel = np.array([[-1, -1, -1],
                          [-1,  9, -1],
                          [-1, -1, -1]])
        sharpened = cv2.filter2D(img, -1, kernel)
        
        # Blend with original (50% sharp, 50% original)
        alpha = 0.5
        enhanced = cv2.addWeighted(img, 1 - alpha, sharpened, alpha, 0)
        
        return enhanced
    
    def _enhance_colors(self, img: np.ndarray) -> np.ndarray:
        """Enhance color saturation"""
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
        
        # Increase saturation
        hsv[:, :, 1] = hsv[:, :, 1] * 1.2
        hsv[:, :, 1] = np.clip(hsv[:, :, 1], 0, 255)
        
        enhanced = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
        return enhanced
    
    def _denoise(self, img: np.ndarray) -> np.ndarray:
        """Reduce noise while preserving details"""
        denoised = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)
        return denoised
    
    def _auto_white_balance(self, img: np.ndarray) -> np.ndarray:
        """Automatic white balance correction"""
        result = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        avg_a = np.average(result[:, :, 1])
        avg_b = np.average(result[:, :, 2])
        
        result[:, :, 1] = result[:, :, 1] - ((avg_a - 128) * (result[:, :, 0] / 255.0) * 1.1)
        result[:, :, 2] = result[:, :, 2] - ((avg_b - 128) * (result[:, :, 0] / 255.0) * 1.1)
        
        result = cv2.cvtColor(result, cv2.COLOR_LAB2BGR)
        return result
    
    def _boost_vibrance(self, img: np.ndarray) -> np.ndarray:
        """Boost vibrance (selective saturation)"""
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
        
        # Calculate saturation mask (boost less saturated colors more)
        sat = hsv[:, :, 1]
        boost = 1.0 + (1.0 - sat / 255.0) * 0.3
        
        hsv[:, :, 1] = hsv[:, :, 1] * boost
        hsv[:, :, 1] = np.clip(hsv[:, :, 1], 0, 255)
        
        enhanced = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
        return enhanced
    
    def _remove_vignette(self, img: np.ndarray) -> np.ndarray:
        """Remove or reduce vignetting effect"""
        rows, cols = img.shape[:2]
        
        # Create radial gradient mask
        X, Y = np.meshgrid(np.arange(cols), np.arange(rows))
        center_x, center_y = cols / 2, rows / 2
        
        distances = np.sqrt((X - center_x) ** 2 + (Y - center_y) ** 2)
        max_dist = np.sqrt(center_x ** 2 + center_y ** 2)
        
        # Normalize distances
        normalized_dist = distances / max_dist
        
        # Create vignette correction mask
        correction = 1.0 + normalized_dist * 0.3
        correction = np.clip(correction, 1.0, 1.5)
        
        # Apply correction
        enhanced = img.astype(np.float32)
        for i in range(3):
            enhanced[:, :, i] = enhanced[:, :, i] * correction
        
        enhanced = np.clip(enhanced, 0, 255).astype(np.uint8)
        return enhanced
    
    def _detail_enhance(self, img: np.ndarray) -> np.ndarray:
        """Enhance fine details"""
        # Apply unsharp masking
        gaussian = cv2.GaussianBlur(img, (0, 0), 2.0)
        enhanced = cv2.addWeighted(img, 1.5, gaussian, -0.5, 0)
        
        return enhanced
    
    def create_before_after_comparison(self, original_path: str, enhanced_path: str, output_path: str):
        """Create side-by-side comparison image"""
        original = cv2.imread(original_path)
        enhanced = cv2.imread(enhanced_path)
        
        # Resize if needed
        h, w = original.shape[:2]
        enhanced = cv2.resize(enhanced, (w, h))
        
        # Create side-by-side
        comparison = np.hstack([original, enhanced])
        
        # Add labels
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(comparison, 'Original', (20, 40), font, 1, (255, 255, 255), 2)
        cv2.putText(comparison, 'Enhanced', (w + 20, 40), font, 1, (255, 255, 255), 2)
        
        cv2.imwrite(output_path, comparison)
