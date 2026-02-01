from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
import os
from PIL import Image
import io
import base64
from transformers import AutoImageProcessor, AutoModelForImageClassification
import torch

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Create uploads folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

# Load the model (using a food classification model from Hugging Face)
# We'll use a ViT model fine-tuned on food images
MODEL_NAME = "nateraw/food"  # Food-101 classification model

print("Loading model... This may take a moment on first run.")
processor = AutoImageProcessor.from_pretrained(MODEL_NAME)
model = AutoModelForImageClassification.from_pretrained(MODEL_NAME)
print("Model loaded successfully!")

# Quality assessment rules based on food categories
FRESHNESS_KEYWORDS = {
    'fresh': ['salad', 'apple', 'orange', 'strawberry', 'carrot', 'broccoli', 'lettuce'],
    'cooked': ['steak', 'pizza', 'burger', 'pasta', 'rice', 'chicken'],
    'baked': ['bread', 'cake', 'cookie', 'donut', 'muffin', 'waffle']
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def assess_quality(food_label, confidence):
    """
    Assess food quality based on the detected food type and model confidence
    Returns: quality status (fresh/okay/avoid) and reasoning
    """
    food_lower = food_label.lower()
    
    # High confidence predictions
    if confidence > 0.7:
        # Check if it's a fresh produce item
        for category in FRESHNESS_KEYWORDS['fresh']:
            if category in food_lower:
                return {
                    'status': 'fresh',
                    'color': '#4caf50',
                    'icon': '✅',
                    'message': f'This {food_label} appears to be fresh produce. High confidence detection.',
                    'confidence': confidence
                }
        
        # Cooked/prepared food
        for category in FRESHNESS_KEYWORDS['cooked']:
            if category in food_lower:
                return {
                    'status': 'okay',
                    'color': '#ff9800',
                    'icon': '👍',
                    'message': f'This {food_label} appears freshly prepared. Consume within recommended time.',
                    'confidence': confidence
                }
        
        # Baked goods
        for category in FRESHNESS_KEYWORDS['baked']:
            if category in food_lower:
                return {
                    'status': 'okay',
                    'color': '#ff9800',
                    'icon': '🍞',
                    'message': f'This {food_label} looks good. Check for staleness if stored for long.',
                    'confidence': confidence
                }
    
    # Medium confidence
    elif confidence > 0.4:
        return {
            'status': 'okay',
            'color': '#ffeb3b',
            'icon': '⚠️',
            'message': f'Detected as {food_label}, but moderate confidence. Inspect visually for quality.',
            'confidence': confidence
        }
    
    # Low confidence - unclear image
    else:
        return {
            'status': 'avoid',
            'color': '#f44336',
            'icon': '❌',
            'message': 'Cannot confidently identify the food. Image quality may be poor or item unclear.',
            'confidence': confidence
        }
    
    # Default for unmatched categories
    return {
        'status': 'okay',
        'color': '#2196f3',
        'icon': 'ℹ️',
        'message': f'Identified as {food_label}. Check freshness based on appearance and smell.',
        'confidence': confidence
    }

def classify_food(image_path):
    """Classify food image using Hugging Face model"""
    try:
        # Load and process image
        image = Image.open(image_path).convert('RGB')
        inputs = processor(images=image, return_tensors="pt")
        
        # Get predictions
        with torch.no_grad():
            outputs = model(**inputs)
            logits = outputs.logits
        
        # Get top prediction
        predicted_class_idx = logits.argmax(-1).item()
        confidence = torch.nn.functional.softmax(logits, dim=-1)[0][predicted_class_idx].item()
        
        # Get label
        food_label = model.config.id2label[predicted_class_idx]
        
        # Get top 3 predictions
        probs = torch.nn.functional.softmax(logits, dim=-1)[0]
        top_3_indices = probs.argsort(descending=True)[:3]
        top_3_predictions = [
            {
                'label': model.config.id2label[idx.item()],
                'confidence': probs[idx].item()
            }
            for idx in top_3_indices
        ]
        
        # Assess quality
        quality_assessment = assess_quality(food_label, confidence)
        
        return {
            'primary_prediction': food_label,
            'primary_confidence': confidence,
            'top_predictions': top_3_predictions,
            'quality': quality_assessment
        }
    
    except Exception as e:
        raise Exception(f"Classification error: {str(e)}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/classify', methods=['POST'])
def classify():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Classify the image
            result = classify_food(filepath)
            
            # Convert image to base64 for display
            with open(filepath, 'rb') as img_file:
                img_data = base64.b64encode(img_file.read()).decode('utf-8')
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'image_data': f'data:image/jpeg;base64,{img_data}',
                'result': result
            })
        
        except Exception as e:
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({'error': str(e)}), 500
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'model': MODEL_NAME})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
