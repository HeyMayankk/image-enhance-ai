let uploadedFilename = null;
let currentAnalysis = null;

// Upload area functionality
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');

uploadArea.addEventListener('click', () => fileInput.click());

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('drag-over');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('drag-over');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFileUpload(files[0]);
    }
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFileUpload(e.target.files[0]);
    }
});

async function handleFileUpload(file) {
    if (!file.type.match('image.*')) {
        showError('Please upload an image file');
        return;
    }

    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById('previewImage').src = e.target.result;
        document.getElementById('uploadedImage').classList.remove('d-none');
        document.getElementById('uploadArea').style.display = 'none';
        document.getElementById('welcomeMessage').style.display = 'none';
        document.getElementById('enhancementOptions').style.display = 'block';
    };
    reader.readAsDataURL(file);

    // Upload to server
    const formData = new FormData();
    formData.append('file', file);

    showLoading('Uploading image...');

    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            uploadedFilename = data.filename;
            hideLoading();
            showSuccess('Image uploaded successfully!');
        } else {
            showError(data.error || 'Upload failed');
        }
    } catch (error) {
        showError('Upload failed: ' + error.message);
    }
}

function resetUpload() {
    uploadedFilename = null;
    currentAnalysis = null;
    document.getElementById('uploadedImage').classList.add('d-none');
    document.getElementById('uploadArea').style.display = 'block';
    document.getElementById('enhancementOptions').style.display = 'none';
    document.getElementById('analysisResults').style.display = 'none';
    document.getElementById('enhancedResult').style.display = 'none';
    document.getElementById('suggestionsResult').style.display = 'none';
    document.getElementById('welcomeMessage').style.display = 'block';
    fileInput.value = '';
}

async function analyzeImage() {
    if (!uploadedFilename) {
        showError('Please upload an image first');
        return;
    }

    showLoading('Analyzing room...');

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ filename: uploadedFilename })
        });

        const data = await response.json();

        if (data.success) {
            currentAnalysis = data.analysis;
            displayAnalysis(data.analysis);
            hideLoading();
            showSuccess('Analysis complete!');
        } else {
            showError(data.error || 'Analysis failed');
        }
    } catch (error) {
        showError('Analysis failed: ' + error.message);
    }
}

function displayAnalysis(analysis) {
    const content = document.getElementById('analysisContent');
    
    let html = `
        <div class="row">
            <div class="col-md-6">
                <h6><i class="fas fa-info-circle text-primary"></i> Room Information</h6>
                <ul class="list-unstyled">
                    <li><strong>Room Type:</strong> ${capitalizeFirst(analysis.room_type)}</li>
                    <li><strong>Description:</strong> ${analysis.description}</li>
                    <li><strong>Dimensions:</strong> ${analysis.image_properties.width} x ${analysis.image_properties.height}px</li>
                </ul>
            </div>
            <div class="col-md-6">
                <h6><i class="fas fa-check-circle text-success"></i> Quality Assessment</h6>
                <ul class="list-unstyled">
                    <li><strong>Brightness:</strong> 
                        <span class="badge ${analysis.quality_assessment.brightness_level === 'good' ? 'bg-success' : 'bg-warning'}">
                            ${analysis.quality_assessment.brightness_level}
                        </span>
                    </li>
                    <li><strong>Sharpness:</strong> 
                        <span class="badge ${analysis.quality_assessment.sharpness_level === 'sharp' ? 'bg-success' : 'bg-warning'}">
                            ${analysis.quality_assessment.sharpness_level}
                        </span>
                    </li>
                    <li><strong>Contrast:</strong> 
                        <span class="badge ${analysis.quality_assessment.contrast_level === 'good' ? 'bg-success' : 'bg-warning'}">
                            ${analysis.quality_assessment.contrast_level}
                        </span>
                    </li>
                </ul>
            </div>
        </div>
    `;

    if (analysis.detected_objects && analysis.detected_objects.length > 0) {
        html += `
            <hr>
            <h6><i class="fas fa-eye text-info"></i> Detected Objects</h6>
            <div class="d-flex flex-wrap gap-2">
                ${analysis.detected_objects.slice(0, 10).map(obj => 
                    `<span class="badge bg-secondary">${obj.name} (${Math.round(obj.confidence * 100)}%)</span>`
                ).join('')}
            </div>
        `;
    }

    content.innerHTML = html;
    document.getElementById('analysisResults').style.display = 'block';
}

async function enhanceImage() {
    if (!uploadedFilename) {
        showError('Please upload an image first');
        return;
    }

    const enhancementType = document.getElementById('enhancementType').value;
    showLoading('Enhancing image... This may take a moment.');

    try {
        const response = await fetch('/enhance', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                filename: uploadedFilename,
                type: enhancementType
            })
        });

        const data = await response.json();

        if (data.success) {
            document.getElementById('enhancedImage').src = data.enhanced_image;
            document.getElementById('enhancedResult').style.display = 'block';
            hideLoading();
            showSuccess('Image enhanced successfully!');
        } else {
            showError(data.error || 'Enhancement failed');
        }
    } catch (error) {
        showError('Enhancement failed: ' + error.message);
    }
}

async function getSuggestions() {
    if (!uploadedFilename) {
        showError('Please upload an image first');
        return;
    }

    // Analyze first if not done
    if (!currentAnalysis) {
        await analyzeImage();
    }

    showLoading('Generating suggestions...');

    try {
        const response = await fetch('/suggestions', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                filename: uploadedFilename,
                analysis: currentAnalysis || {}
            })
        });

        const data = await response.json();

        if (data.success) {
            displaySuggestions(data.suggestions);
            hideLoading();
            showSuccess('Suggestions generated!');
        } else {
            showError(data.error || 'Failed to get suggestions');
        }
    } catch (error) {
        showError('Failed to get suggestions: ' + error.message);
    }
}

function displaySuggestions(suggestions) {
    const content = document.getElementById('suggestionsContent');
    
    let html = '<div class="list-group">';
    suggestions.forEach(suggestion => {
        html += `
            <div class="list-group-item">
                <p class="mb-0">${suggestion}</p>
            </div>
        `;
    });
    html += '</div>';

    content.innerHTML = html;
    document.getElementById('suggestionsResult').style.display = 'block';
}

function downloadImage() {
    const img = document.getElementById('enhancedImage');
    const link = document.createElement('a');
    link.href = img.src;
    link.download = 'enhanced_room_image.jpg';
    link.click();
}

// Utility functions
function showLoading(message) {
    document.getElementById('loadingText').textContent = message;
    document.getElementById('loadingIndicator').classList.remove('d-none');
}

function hideLoading() {
    document.getElementById('loadingIndicator').classList.add('d-none');
}

function showSuccess(message) {
    // You can implement a toast notification here
    console.log('Success:', message);
}

function showError(message) {
    hideLoading();
    alert('Error: ' + message);
    console.error('Error:', message);
}

function capitalizeFirst(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}
