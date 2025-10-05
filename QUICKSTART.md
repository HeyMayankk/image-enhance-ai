# Quick Start Guide - AI Room Enhancement Tool

## For Complete Beginners 🌟

### What You Need Before Starting:

1. **Python** - Download from https://www.python.org/downloads/
   - During installation, CHECK ✅ "Add Python to PATH"
   - Minimum version: Python 3.8

2. **Text Editor** (You already have VS Code! ✅)

---

## Installation Steps (Windows PowerShell)

### 1️⃣ Open PowerShell in the Project Folder
```powershell
cd "c:\Users\mayan\OneDrive\Desktop\AI\image enhance ai"
```

### 2️⃣ Create Virtual Environment
```powershell
python -m venv venv
```

### 3️⃣ Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

**Note**: If you get an error about execution policy, run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 4️⃣ Install All Requirements
```powershell
pip install -r requirements.txt
```
⏱️ This will take 5-10 minutes (downloads ~2GB of AI models)

### 5️⃣ Create .env File
```powershell
copy .env.example .env
```

### 6️⃣ Run the Application
```powershell
python app.py
```

### 7️⃣ Open Your Browser
Go to: **http://localhost:5000**

---

## Testing the App

1. **Upload a room image** (any photo of a room)
2. **Click "Analyze Room"** - See AI analysis
3. **Click "Enhance Image"** - Get enhanced version
4. **Click "Get Suggestions"** - Receive improvement tips

---

## Common Issues & Solutions

### ❌ "python is not recognized"
**Solution**: Install Python and add to PATH, then restart PowerShell

### ❌ "cannot be loaded because running scripts is disabled"
**Solution**: Run this command in PowerShell (as Admin):
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### ❌ "Port 5000 is already in use"
**Solution**: 
1. Stop any running apps on port 5000, OR
2. Edit `app.py` and change `port=5000` to `port=5001`

### ❌ Models download very slowly
**Solution**: 
- Be patient, first download is ~2GB
- Ensure stable internet connection
- Models only download once

---

## After Installation

**Next time you want to run the app:**

```powershell
# 1. Navigate to folder
cd "c:\Users\mayan\OneDrive\Desktop\AI\image enhance ai"

# 2. Activate environment
.\venv\Scripts\Activate.ps1

# 3. Run app
python app.py
```

---

## Stopping the App

Press `Ctrl + C` in the terminal

---

## Requirements Summary

| Requirement | Size | Purpose |
|------------|------|---------|
| Python 3.8+ | ~100MB | Programming language |
| PyTorch | ~800MB | AI framework |
| AI Models | ~1.5GB | BLIP & DETR models |
| Other packages | ~200MB | Flask, OpenCV, etc. |
| **Total** | **~2.6GB** | Full installation |

---

## What Each File Does

- `app.py` - Main web server (Flask)
- `ai_analyzer.py` - AI brain for analyzing rooms
- `image_enhancer.py` - Image enhancement algorithms
- `requirements.txt` - List of needed Python packages
- `templates/index.html` - Web page you see in browser
- `static/` - CSS styles and JavaScript code

---

## Tips for Best Results

1. **Use good quality images** (not too small)
2. **Well-lit photos** work best
3. **Clear room shots** (not too cluttered)
4. **Try different enhancement modes** to see what works best
5. **Read the AI suggestions** - they're helpful!

---

## System Requirements

- **OS**: Windows 10/11, macOS, Linux
- **RAM**: 4GB minimum (8GB recommended)
- **Storage**: 3GB free space
- **Internet**: Required for first setup

---

**🎉 You're all set! Start enhancing room images with AI!**
