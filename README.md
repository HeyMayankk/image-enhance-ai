# 🏠 AI Room Enhancement Tool

> 💰 **100% FREE & OPEN SOURCE** - No API costs, no subscriptions, no limits!  
> 🔒 **Privacy-First** - All AI processing runs locally on your machine  
> ⚡ **Cost Comparison:** Proprietary APIs charge $0.02-2.00 per image. This tool: **$0.00**

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Open Source](https://img.shields.io/badge/Open%20Source-❤️-success.svg)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)
![Stars](https://img.shields.io/github/stars/HeyMayankk/image-enhance-ai?style=social)

**Transform ordinary room photos into stunning real estate images with AI**

[🚀 Quick Start](#-quick-start) • [📸 Demo](#-demo) • [✨ Features](#-features) • [📖 Documentation](#-documentation) • [🤝 Contributing](#-contributing)

</div>

---

## 📖 Table of Contents

- [About](#about)
- [Why Open Source?](#why-open-source) 🆓
- [Features](#-features)
- [Demo](#-demo)
- [Quick Start](#-quick-start)
- [Installation](#-installation)
- [Usage](#-usage)
- [Tech Stack](#-tech-stack)
- [Free Deployment](#-free-deployment) 🚀
- [API Documentation](#-api-documentation)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## About

An **open-source, AI-powered tool** that analyzes and enhances room photos for real estate professionals, photographers, and homeowners. Upload an image of an empty or dark room, and the AI will:
- 🔍 Analyze the room type and quality
- ✨ Enhance the photo professionally
- 💡 Provide expert improvement suggestions

### 🎯 Why This Tool?

**❌ Proprietary APIs are EXPENSIVE:**
- OpenAI DALL-E: $20 per 1,000 images
- Midjourney: $10-60/month subscription
- Stability AI: $0.002-0.01 per image

**✅ This Tool is 100% FREE:**
- **$0 Cost** - No API fees, no subscriptions
- **Privacy-First** - All processing runs locally on your machine
- **Open Source** - Free forever, use anywhere, modify as needed
- **No Limits** - Process unlimited images
- **Offline Capable** - No internet required after setup

**Perfect for:** Real estate agents, photographers, homeowners, students, anyone who can't afford expensive AI tools!

---

## 🆓 Why Open Source?

### You Have Options:

| Feature | Proprietary APIs (OpenAI, etc.) | This Tool (Open Source) |
|---------|--------------------------------|------------------------|
| **Cost for 1,000 images** | $20-2,000 | **$0** ✅ |
| **Privacy** | Images sent to third-party | 100% local ✅ |
| **Limits** | Rate limits, quotas | Unlimited ✅ |
| **Offline** | Requires internet | Works offline ✅ |
| **Customizable** | No | Yes ✅ |
| **Dependency** | If API shuts down, you're done | Yours forever ✅ |

**Learn more:** Read [WHY_OPEN_SOURCE.md](WHY_OPEN_SOURCE.md) for complete comparison

### Free Resources:
- 📖 [Free AI Models Guide](FREE_AI_MODELS.md) - Add more AI features for $0
- 🚀 [Free Hosting Guide](FREE_HOSTING.md) - Deploy for millions without cost
- 🎯 [GitHub Publishing](GITHUB_PUBLISH.md) - Share with the world

---

## ✨ Features

- **🔍 AI Room Analysis**: Automatically detect room type, objects, and features using open-source AI models
- **✨ Professional Enhancement**: Enhance images with multiple enhancement modes:
  - Auto Enhance (Smart automatic adjustments)
  - Professional Real Estate (Multi-stage enhancement pipeline)
  - Brightness & Lighting (Exposure optimization)
  - HDR Effect (Dramatic enhancement)
- **💡 Smart Suggestions**: Get AI-powered recommendations for:
  - Lighting improvements
  - Room staging
  - Photo quality optimization
  - Real estate best practices
- **🎨 Quality Assessment**: Automatic analysis of:
  - Brightness levels
  - Image sharpness
  - Contrast quality
  - Color analysis
- **🖼️ Object Detection**: Identify furniture and objects in the room
- **📱 Modern UI**: Responsive, user-friendly web interface

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework
- **PyTorch** - Deep learning framework
- **Transformers (Hugging Face)** - AI models
- **OpenCV** - Image processing
- **Pillow** - Image manipulation

### AI Models (All Open Source!)
- **BLIP** (Salesforce) - Image captioning and description
- **DETR** (Facebook) - Object detection
- Custom image enhancement algorithms

### Frontend
- **HTML5/CSS3/JavaScript**
- **Bootstrap 5** - UI framework
- **Font Awesome** - Icons

## 📋 Requirements

Before you begin, you need:

1. **Python 3.8 or higher** installed on your system
2. **pip** (Python package manager)
3. **Git** (optional, for cloning)

### System Requirements
- **RAM**: Minimum 4GB (8GB+ recommended for faster AI processing)
- **Storage**: ~2GB for AI models
- **Internet**: Required for first-time model downloads

## 🚀 Installation & Setup

### Step 1: Clone or Download the Project

```bash
# Option 1: Clone with Git
git clone <your-repo-url>
cd "image enhance ai"

# Option 2: Or simply navigate to your project folder
cd "c:\Users\mayan\OneDrive\Desktop\AI\image enhance ai"
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Windows (Command Prompt)
python -m venv venv
venv\Scripts\activate.bat

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: First installation will take 5-10 minutes as it downloads AI models (~1-2GB).

### Step 4: Set Up Environment (Optional)

```bash
# Copy the example environment file
copy .env.example .env

# Edit .env if needed (default values work fine)
```

### Step 5: Run the Application

```bash
python app.py
```

You should see:
```
🚀 Starting AI Room Enhancement Tool...
📸 Upload room images to get AI-powered analysis and enhancements
🌐 Access the application at: http://localhost:5000
```

### Step 6: Open in Browser

Open your web browser and go to:
```
http://localhost:5000
```

## 📖 How to Use

### 1. Upload an Image
- Drag & drop a room image or click to browse
- Supports: JPG, PNG, WEBP formats
- Maximum file size: 16MB

### 2. Analyze the Room
- Click "Analyze Room" button
- AI will detect:
  - Room type (bedroom, living room, etc.)
  - Objects and furniture
  - Image quality metrics
  - Color analysis

### 3. Enhance the Image
- Select enhancement type from dropdown:
  - **Auto Enhance**: Best for most situations
  - **Professional Real Estate**: Advanced multi-stage enhancement
  - **Brightness & Lighting**: Fix exposure issues
  - **HDR Effect**: Dramatic enhancement for impact
- Click "Enhance Image"
- Download the enhanced result

### 4. Get Suggestions
- Click "Get Suggestions"
- Receive personalized recommendations for:
  - Lighting improvements
  - Staging advice
  - Photo quality enhancements
  - Real estate best practices

## 🎯 Use Cases

Perfect for:
- **Real Estate Agents**: Quickly improve property photos
- **Property Photographers**: Pre-process and enhance images
- **Home Stagers**: Analyze rooms and get improvement ideas
- **Interior Designers**: Evaluate spaces and lighting
- **Homeowners**: Improve photos for listings

## 🔧 Configuration

Edit `.env` file to customize:

```env
# Flask settings
FLASK_ENV=development
SECRET_KEY=your-secret-key

# Upload settings
UPLOAD_FOLDER=uploads
MAX_FILE_SIZE=16777216  # 16MB in bytes

# Optional: Replicate API for advanced features
REPLICATE_API_TOKEN=your_token_here
```

## 📁 Project Structure

```
image enhance ai/
├── app.py                  # Main Flask application
├── ai_analyzer.py          # AI analysis module
├── image_enhancer.py       # Image enhancement module
├── requirements.txt        # Python dependencies
├── .env.example           # Environment template
├── .gitignore             # Git ignore file
├── README.md              # This file
├── templates/
│   └── index.html         # Web interface
├── static/
│   ├── script.js          # Frontend JavaScript
│   └── style.css          # Custom styles
├── uploads/               # Uploaded images (auto-created)
└── output/                # Enhanced images (auto-created)
```

## 🤖 AI Models Used

All models are **open source** and downloaded automatically on first use:

1. **BLIP (Salesforce/blip-image-captioning-base)**
   - Purpose: Generate room descriptions
   - Size: ~990MB
   - License: BSD-3-Clause

2. **DETR (facebook/detr-resnet-50)**
   - Purpose: Object detection
   - Size: ~160MB
   - License: Apache 2.0

## 🐛 Troubleshooting

### Models not downloading?
- Ensure you have stable internet connection
- Check firewall/proxy settings
- Models download from Hugging Face (huggingface.co)

### Out of memory errors?
- Close other applications
- Process smaller images
- Use CPU mode (automatically enabled if no GPU)

### Port 5000 already in use?
Edit `app.py` and change:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use different port
```

### Upload fails?
- Check file size (max 16MB)
- Ensure file is valid image format
- Check folder permissions

---

## 🚀 Free Deployment

Deploy your app to millions of users **for FREE**!

### Recommended: Hugging Face Spaces (FREE GPU!)
```bash
# Best for AI apps - includes FREE GPU support!
# See FREE_HOSTING.md for complete guide
```

### Other Free Options:
- **Render.com** - 750 hours/month free
- **Railway.app** - $5 free credit monthly  
- **Fly.io** - 3 free VMs
- **Vercel** - 100GB bandwidth/month

**📖 Full Guide:** [FREE_HOSTING.md](FREE_HOSTING.md) - Deploy in 5 minutes, $0 cost!

### Cost Comparison:

| Users/Month | Proprietary API Cost | Your Hosting Cost |
|-------------|---------------------|-------------------|
| 1,000 | $50-500 | **$0** (free tier) |
| 10,000 | $500-5,000 | **$0-7** (free or cheap VPS) |
| 100,000 | $5,000-50,000 | **$12-50** (optimized hosting) |

**You can serve 100,000 users for less than $50/month!**

---

## 🔄 Updates & Improvements

Future enhancements could include:
- Virtual staging with AI-generated furniture (FREE with Stable Diffusion!)
- Super-resolution upscaling (FREE with Real-ESRGAN!)
- Batch processing multiple images
- Before/after comparison view
- Export to PDF with analysis report
- Integration with cloud storage
- Advanced AI models for room redesign

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Credits

Built with:
- [Flask](https://flask.palletsprojects.com/)
- [PyTorch](https://pytorch.org/)
- [Hugging Face Transformers](https://huggingface.co/transformers/)
- [OpenCV](https://opencv.org/)
- [Bootstrap](https://getbootstrap.com/)

AI Models by:
- Salesforce Research (BLIP)
- Meta AI (DETR)

## 👨‍💻 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review error messages in the terminal
3. Ensure all dependencies are installed correctly

## 🎉 Quick Start Summary

```bash
# 1. Navigate to project
cd "c:\Users\mayan\OneDrive\Desktop\AI\image enhance ai"

# 2. Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open browser
# Go to http://localhost:5000
```

**That's it! You're ready to enhance room images with AI!** 🚀

---

Made with ❤️ for real estate professionals and photographers
