import gradio as gr
from PIL import Image
import os
from ai_analyzer import RoomAnalyzer
from image_enhancer import ImageEnhancer

# Initialize models
print("🔄 Initializing AI models...")
analyzer = RoomAnalyzer()
enhancer = ImageEnhancer()
print("✅ Models ready!")

def process_image(image, enhancement_mode, get_analysis=True, get_suggestions=True):
    """Process uploaded image with AI analysis and enhancement"""
    
    results = {}
    
    # Save temporary image
    temp_path = "temp_upload.jpg"
    if isinstance(image, str):
        image = Image.open(image)
    image.save(temp_path)
    
    # Analyze room if requested
    if get_analysis:
        print("🔍 Analyzing room...")
        analysis = analyzer.analyze_room(temp_path)
        results['analysis'] = analysis
    
    # Enhance image
    print(f"✨ Enhancing image with mode: {enhancement_mode}")
    enhanced_image = enhancer.enhance_image(temp_path, enhancement_mode)
    
    # Generate suggestions if requested
    if get_suggestions:
        print("💡 Generating suggestions...")
        suggestions = generate_suggestions(results.get('analysis', {}))
        results['suggestions'] = suggestions
    
    # Clean up
    if os.path.exists(temp_path):
        os.remove(temp_path)
    
    # Format output
    analysis_text = format_analysis(results.get('analysis', {}))
    suggestions_text = format_suggestions(results.get('suggestions', []))
    
    return enhanced_image, analysis_text, suggestions_text

def format_analysis(analysis):
    """Format analysis results as readable text"""
    if not analysis:
        return "Analysis not performed"
    
    text = "## 🏠 Room Analysis\n\n"
    text += f"**Room Type:** {analysis.get('room_type', 'Unknown')}\n\n"
    
    if 'quality_assessment' in analysis:
        qa = analysis['quality_assessment']
        text += "### Quality Assessment:\n"
        text += f"- **Brightness:** {qa.get('brightness', 'N/A')}\n"
        text += f"- **Sharpness:** {qa.get('sharpness', 'N/A')}\n"
        text += f"- **Contrast:** {qa.get('contrast', 'N/A')}\n\n"
    
    if 'color_analysis' in analysis:
        ca = analysis['color_analysis']
        text += "### Color Analysis:\n"
        text += f"- **Dominant Colors:** {', '.join(ca.get('dominant_colors', []))}\n"
        text += f"- **Overall Tone:** {ca.get('overall_tone', 'N/A')}\n\n"
    
    if 'description' in analysis:
        text += f"### AI Description:\n{analysis['description']}\n"
    
    return text

def format_suggestions(suggestions):
    """Format suggestions as readable text"""
    if not suggestions:
        return "No suggestions available"
    
    text = "## 💡 Improvement Suggestions\n\n"
    for i, suggestion in enumerate(suggestions, 1):
        text += f"{i}. {suggestion}\n"
    
    return text

def generate_suggestions(analysis):
    """Generate improvement suggestions based on analysis"""
    suggestions = []
    
    if not analysis:
        return ["Upload an image and analyze it to get personalized suggestions!"]
    
    # Brightness suggestions
    qa = analysis.get('quality_assessment', {})
    brightness = qa.get('brightness', '')
    
    if 'dark' in brightness.lower() or 'dim' in brightness.lower():
        suggestions.append("💡 Increase lighting - Open curtains, turn on lights, or shoot during daytime")
        suggestions.append("📸 Adjust exposure settings or use photo editing to brighten the image")
    
    # Sharpness suggestions
    sharpness = qa.get('sharpness', '')
    if 'blurry' in sharpness.lower() or 'low' in sharpness.lower():
        suggestions.append("📷 Use a tripod or stabilize your camera to reduce blur")
        suggestions.append("🎯 Ensure proper focus on key room features")
    
    # General suggestions
    suggestions.append("🧹 Declutter the space - Remove personal items and excess furniture")
    suggestions.append("🎨 Stage the room - Add small decorative elements for visual appeal")
    suggestions.append("📐 Use wide-angle lens to capture more of the room")
    suggestions.append("🌅 Shoot during golden hour (early morning or late afternoon) for best natural light")
    
    return suggestions

# Create Gradio interface
with gr.Blocks(title="AI Room Enhancement Tool", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🏠 AI Room Enhancement Tool
    
    **Transform ordinary room photos into stunning real estate images using AI!**
    
    ✨ **100% FREE & Open Source** | 🔒 **Privacy-First** | 💰 **No API Costs**
    
    ---
    """)
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 📤 Upload & Configure")
            
            input_image = gr.Image(
                label="Upload Room Photo",
                type="pil",
                height=300
            )
            
            enhancement_mode = gr.Radio(
                choices=["auto", "professional", "brightness", "hdr"],
                value="auto",
                label="Enhancement Mode",
                info="Select how to enhance your image"
            )
            
            with gr.Accordion("Options", open=False):
                analyze_checkbox = gr.Checkbox(label="Analyze Room", value=True)
                suggestions_checkbox = gr.Checkbox(label="Get Suggestions", value=True)
            
            process_btn = gr.Button("✨ Enhance Image", variant="primary", size="lg")
            
            gr.Markdown("""
            ---
            ### 📖 Enhancement Modes:
            - **Auto**: Smart automatic adjustments
            - **Professional**: Multi-stage enhancement pipeline
            - **Brightness**: Optimize lighting and exposure
            - **HDR**: Dramatic high dynamic range effect
            """)
        
        with gr.Column(scale=1):
            gr.Markdown("### ✨ Enhanced Result")
            
            output_image = gr.Image(
                label="Enhanced Image",
                type="pil",
                height=300
            )
            
            gr.Markdown("💾 *Click the download icon above to save the enhanced image*")
    
    with gr.Row():
        with gr.Column():
            analysis_output = gr.Markdown(label="Room Analysis")
        
        with gr.Column():
            suggestions_output = gr.Markdown(label="Suggestions")
    
    with gr.Accordion("ℹ️ About This Tool", open=False):
        gr.Markdown("""
        ### 🎯 Features:
        - **AI Room Analysis**: Automatically detect room type and quality using BLIP model
        - **Professional Enhancement**: 4 enhancement modes powered by OpenCV
        - **Smart Suggestions**: Get personalized improvement recommendations
        - **Privacy-First**: All processing on Hugging Face (no third-party APIs)
        - **Free Forever**: No costs, no limits, no subscriptions
        
        ### 💰 Why This Tool?
        Proprietary APIs charge $0.02-2.00 per image. This tool: **$0.00**
        
        ### 🛠️ Tech Stack:
        Python, Flask, PyTorch, Transformers (BLIP), OpenCV
        
        ### 📖 Source Code:
        [GitHub Repository](https://github.com/HeyMayankk/image-enhance-ai)
        
        ### 📝 License:
        MIT License - Free to use, modify, and distribute
        
        ---
        Made with ❤️ by [HeyMayankk](https://github.com/HeyMayankk)
        """)
    
    process_btn.click(
        fn=process_image,
        inputs=[input_image, enhancement_mode, analyze_checkbox, suggestions_checkbox],
        outputs=[output_image, analysis_output, suggestions_output]
    )

if __name__ == "__main__":
    demo.launch(
        share=False,
        server_name="0.0.0.0",
        server_port=7860
    )
