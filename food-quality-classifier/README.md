# 🍎 Food Freshness & Quality Classifier

An AI-powered image classification system that assesses food quality and freshness from user-uploaded images using pre-trained computer vision models.

## 🌟 Features

- **Food Recognition**: Identifies food items from images with high accuracy
- **Quality Assessment**: Classifies food as fresh, okay, or avoid based on type and confidence
- **Multiple Predictions**: Shows top 3 possible food matches with confidence scores
- **Real-time Processing**: Instant analysis with visual feedback
- **User-Friendly Interface**: Drag-and-drop image upload with responsive design
- **Confidence Metrics**: Visual confidence bars showing prediction reliability

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **ML Framework**: PyTorch, Hugging Face Transformers
- **Model**: Vision Transformer (ViT) fine-tuned on Food-101 dataset
- **Image Processing**: Pillow (PIL)
- **Frontend**: HTML, CSS, JavaScript

## 📋 Prerequisites

- Python 3.8 or higher
- pip package manager
- 2GB+ RAM (for model inference)

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/food-quality-classifier.git
cd food-quality-classifier
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

Note: First run will download the pre-trained model (~500MB). This is a one-time download.

4. **Run the application**
```bash
python app.py
```

5. **Open in browser**
```
http://localhost:5001
```

## 📖 Usage

1. **Upload Image**: Click the upload area or drag and drop a food image
2. **Analyze**: Click "Analyze Food Quality" button
3. **View Results**: 
   - Primary food identification
   - Quality status (Fresh/Okay/Avoid)
   - Confidence level with visual bar
   - Top 3 predictions with probabilities

### Supported Image Formats
- JPEG/JPG
- PNG
- WEBP

### File Size Limit
- Maximum: 16MB

## 🎯 Classification Categories

The model can identify 101 different food categories including:

**Fresh Produce**: Apple, Orange, Strawberry, Carrot, Broccoli, Lettuce
**Cooked Items**: Steak, Pizza, Burger, Pasta, Chicken, Rice
**Baked Goods**: Bread, Cake, Cookie, Donut, Muffin
**And many more...**

## 🔍 How It Works

1. **Image Upload**: User uploads a food image
2. **Preprocessing**: Image is processed and normalized
3. **Classification**: Vision Transformer model analyzes the image
4. **Quality Assessment**: Algorithm determines freshness based on:
   - Food category (fresh produce vs. cooked vs. baked)
   - Model confidence score
   - Quality indicators
5. **Results Display**: Shows food type, quality status, and recommendations

## 🏗️ Project Structure

```
food-quality-classifier/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file
├── README.md             # This file
│
├── templates/
│   └── index.html        # Web interface
│
└── uploads/              # Temporary image storage (gitignored)
```

## 🌐 API Endpoints

- `GET /` - Main web interface
- `POST /classify` - Upload and classify food image
- `GET /health` - Health check endpoint

### Example API Request

```bash
curl -X POST http://localhost:5001/classify \
  -F "image=@path/to/food.jpg"
```

## 💡 Why This Project Stands Out

1. **Computer Vision Fundamentals**: Demonstrates practical ML application
2. **Real-Life Use Case**: Solves actual problem of food waste and safety
3. **Production-Ready**: Proper error handling and user experience
4. **Pre-trained Models**: Leverages Hugging Face ecosystem
5. **Better Than Meme Projects**: Practical utility over novelty

## 🎨 Quality Assessment Logic

```python
High Confidence (>70%) + Fresh Produce → ✅ Fresh
High Confidence (>70%) + Cooked Food → 👍 Okay
Medium Confidence (40-70%) → ⚠️ Okay (inspect visually)
Low Confidence (<40%) → ❌ Avoid (unclear image)
```

## 🔄 Future Enhancements

- [ ] Ripeness detection for fruits
- [ ] Spoilage detection using additional visual cues
- [ ] Multi-image batch processing
- [ ] Expiry date prediction
- [ ] Nutritional information display
- [ ] Mobile app version
- [ ] Integration with recipe suggestions
- [ ] Food waste tracking

## 🐛 Troubleshooting

**Issue**: "Model download failed"
- **Solution**: Check internet connection, model will auto-download on first run

**Issue**: "Out of memory error"
- **Solution**: Close other applications, or use a smaller model variant

**Issue**: "Image classification takes too long"
- **Solution**: First run downloads model (~500MB), subsequent runs are faster

## 📊 Model Performance

- **Model**: `nateraw/food` (ViT-base)
- **Dataset**: Food-101 (101 food categories)
- **Accuracy**: ~85% on test set
- **Inference Time**: ~1-3 seconds per image (CPU)

## 📄 License

MIT License - feel free to use this project for learning or commercial purposes.

## 👨‍💻 Author

Built to demonstrate practical computer vision and ML engineering skills.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📚 Resume Line

*Built an image classification system using pre-trained vision models to assess food quality from user-uploaded images.*

## 🔗 Resources

- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [Food-101 Dataset](https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/)
- [PyTorch Documentation](https://pytorch.org/docs/stable/index.html)

---

**Keywords**: #ComputerVision #MachineLearning #Python #Flask #PyTorch #HuggingFace #ImageClassification #AI #DeepLearning #FoodTech
