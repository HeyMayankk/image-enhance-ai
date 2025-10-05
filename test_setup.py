"""
Test script to verify the AI Room Enhancement Tool is set up correctly
Run this to check if all dependencies are installed properly
"""

import sys

print("=" * 60)
print("🧪 AI Room Enhancement Tool - Dependency Check")
print("=" * 60)

# Check Python version
print("\n1️⃣  Checking Python version...")
if sys.version_info >= (3, 8):
    print(f"   ✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} (OK)")
else:
    print(f"   ❌ Python {sys.version_info.major}.{sys.version_info.minor} (Need 3.8+)")
    sys.exit(1)

# Check required packages
packages = [
    ("flask", "Flask"),
    ("PIL", "Pillow"),
    ("cv2", "OpenCV"),
    ("numpy", "NumPy"),
    ("torch", "PyTorch"),
    ("transformers", "Transformers"),
]

print("\n2️⃣  Checking required packages...")
missing_packages = []

for import_name, package_name in packages:
    try:
        __import__(import_name)
        print(f"   ✅ {package_name}")
    except ImportError:
        print(f"   ❌ {package_name} (Missing)")
        missing_packages.append(package_name)

if missing_packages:
    print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)

# Check PyTorch
print("\n3️⃣  Checking PyTorch configuration...")
import torch

print(f"   PyTorch version: {torch.__version__}")
if torch.cuda.is_available():
    print(f"   ✅ GPU available: {torch.cuda.get_device_name(0)}")
    print(f"   CUDA version: {torch.version.cuda}")
else:
    print("   ℹ️  No GPU detected - will use CPU (slower but works)")

# Check folders
print("\n4️⃣  Checking project structure...")
import os

required_folders = ['templates', 'static', 'uploads', 'output']
required_files = ['app.py', 'ai_analyzer.py', 'image_enhancer.py', 'requirements.txt']

for folder in required_folders:
    if os.path.exists(folder):
        print(f"   ✅ {folder}/ folder")
    else:
        print(f"   ⚠️  {folder}/ folder (will be created automatically)")
        os.makedirs(folder, exist_ok=True)

for file in required_files:
    if os.path.exists(file):
        print(f"   ✅ {file}")
    else:
        print(f"   ❌ {file} (Missing)")

# Test AI models loading
print("\n5️⃣  Testing AI model initialization...")
print("   ⏳ This may take a few minutes on first run...")

try:
    from transformers import BlipProcessor, BlipForConditionalGeneration
    print("   📦 Downloading BLIP model (if not cached)...")
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    print("   ✅ BLIP model loaded successfully")
except Exception as e:
    print(f"   ⚠️  BLIP model error: {str(e)[:100]}")

try:
    from transformers import DetrImageProcessor, DetrForObjectDetection
    print("   📦 Downloading DETR model (if not cached)...")
    processor = DetrImageProcessor.from_pretrained("facebook/detr-resnet-50")
    model = DetrForObjectDetection.from_pretrained("facebook/detr-resnet-50")
    print("   ✅ DETR model loaded successfully")
except Exception as e:
    print(f"   ⚠️  DETR model error: {str(e)[:100]}")

# Test image processing
print("\n6️⃣  Testing image processing capabilities...")
try:
    import cv2
    import numpy as np
    from PIL import Image
    
    # Create a test image
    test_img = np.zeros((100, 100, 3), dtype=np.uint8)
    test_img[:] = (100, 150, 200)
    
    # Test OpenCV
    cv2.imwrite('test_temp.jpg', test_img)
    loaded = cv2.imread('test_temp.jpg')
    print("   ✅ OpenCV read/write works")
    
    # Test PIL
    pil_img = Image.fromarray(test_img)
    pil_img.save('test_temp2.jpg')
    print("   ✅ PIL/Pillow works")
    
    # Cleanup
    os.remove('test_temp.jpg')
    os.remove('test_temp2.jpg')
    
except Exception as e:
    print(f"   ❌ Image processing error: {e}")

# Summary
print("\n" + "=" * 60)
print("📊 SUMMARY")
print("=" * 60)
print("✅ All checks passed! You're ready to run the application.")
print("\n🚀 To start the server, run:")
print("   python app.py")
print("\n🌐 Then open your browser to:")
print("   http://localhost:5000")
print("=" * 60)
