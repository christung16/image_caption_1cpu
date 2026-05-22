# 🖼️ Nano Image Captioning Web App

A lightweight, memory-efficient Flask application that generates captions for images using AI. **Optimized for low-resource servers with only 1 CPU and 1GB RAM!**

Perfect for:
- 🎓 Teaching Python and AI concepts to secondary students
- 🚀 Deploying on budget VPS servers
- 💻 Running on single-core machines
- 🌱 Learning web development and machine learning

## 🎯 Features

- **Ultra-lightweight**: Only 10.1M parameters (vs. 1.6B+ for typical models)
- **Low memory**: Runs in ~200-300MB RAM
- **CPU-optimized**: No GPU required
- **Fast inference**: ~2-5 seconds per image on single CPU
- **Educational**: Heavily commented code perfect for learning
- **Production-ready**: Suitable for deployment on budget servers

## 📊 Server Requirements

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| CPU | 1 core | 2+ cores |
| RAM | 1GB | 2GB |
| Storage | 500MB | 1GB |
| OS | Ubuntu 20.04+ | Ubuntu 22.04+ |

## 🚀 Quick Start

### 1. Clone or Download This Project

```bash
cd ~/projects
# If you have git:
git clone <your-repo-url> image_caption_1cpu
# Or just download and extract the files
```

### 2. Install Python Dependencies

```bash
cd image_caption_1cpu
pip install -r requirements.txt
```

**Note**: First-time installation will download ~500MB of dependencies including:
- PyTorch (CPU version)
- Transformers library
- PIL/Pillow for image processing

### 3. Download the AI Model (First Time Only)

The nano-image-captioning model will be automatically downloaded when you first run the app. It's only ~40MB!

```bash
python app.py
```

The model will be cached in `~/.cache/huggingface/` for future use.

### 4. Open in Browser

Visit: **http://127.0.0.1:5000**

## 🎮 How to Use

1. Enter an image URL in the input field
2. Click "Generate Caption"
3. Wait 2-5 seconds for AI processing
4. See the generated caption appear!

### Example Image URLs to Try:

```
https://images.unsplash.com/photo-1506748686214-e9df14d4d9d0
https://images.unsplash.com/photo-1472214103451-9374bd1c798e
https://images.unsplash.com/photo-1518791841217-8f162f1e1131
```

## 📁 Project Structure

```
image_caption_1cpu/
├── app.py                      # Main Flask application
├── templates/
│   └── index.html             # Web interface
├── static/
│   └── style.css              # Styling
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── QUICK_START.md            # Student quick reference
└── DEPLOYMENT.md             # Production deployment guide
```

## 🧠 How It Works

### The AI Model

We use **cnmoro/nano-image-captioning**, a tiny vision-language model that:

1. **Vision Encoder**: Analyzes the image and extracts visual features
2. **Language Decoder**: Converts visual features into natural language text
3. **Parameters**: Only 10.1 million (100x smaller than GPT-2!)

### The Process

```
Image URL → Download → Preprocess → AI Model → Caption Text
           (requests)  (PIL)       (PyTorch)    (Transformers)
```

## 🎓 Educational Concepts

This project teaches:

### Python Basics
- Functions and variables
- Error handling with try/except
- Working with dictionaries and JSON
- Importing and using libraries

### Web Development
- Flask web framework
- HTTP GET/POST requests
- JSON API responses
- HTML templates
- CSS styling

### AI/Machine Learning
- Loading pre-trained models
- Image preprocessing
- Model inference
- Token generation and decoding
- Memory-efficient ML

### DevOps
- Virtual environments
- Package management
- Server deployment
- Resource optimization

## ⚙️ Configuration

### For Development (Your Computer)

```python
# In app.py, line 270:
app.run(
    debug=True,           # Show detailed errors
    host="127.0.0.1",    # Localhost only
    port=5000,           # Default port
    threaded=True        # Handle multiple requests
)
```

### For Production (Ubuntu Server)

```python
# In app.py, line 270:
app.run(
    debug=False,         # Hide error details
    host="0.0.0.0",     # Accept external connections
    port=5000,          # Or use 80 with sudo
    threaded=True       # Handle concurrent users
)
```

## 🐛 Troubleshooting

### Model Download Fails

**Problem**: SSL certificate errors or download timeout

**Solutions**:
```bash
# Option 1: Update pip and retry
pip install --upgrade pip
pip install -r requirements.txt

# Option 2: Set environment variable
export HF_HOME=~/.cache/huggingface
python app.py

# Option 3: Download manually
python -c "from transformers import AutoTokenizer; AutoTokenizer.from_pretrained('cnmoro/nano-image-captioning')"
```

### Out of Memory Error

**Problem**: Server runs out of RAM

**Solutions**:
```bash
# Check memory usage
free -h

# Create swap space (if needed)
sudo fallocate -l 1G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile

# Reduce concurrent workers
# Edit app.py: threaded=False
```

### Port Already in Use

**Problem**: Port 5000 is already used by another application

**Solution**:
```bash
# Use a different port
# Edit app.py: port=8000

# Or kill the process using port 5000
sudo lsof -t -i:5000 | xargs kill -9
```

### Image Download Fails

**Problem**: Cannot download images from some URLs

**Common Causes**:
- URL is invalid or image no longer exists
- Website blocks automated downloads
- Firewall or network issues
- Image format not supported

**Solutions**:
- Try a different image URL
- Use direct image links (ending in .jpg, .png, etc.)
- Check server internet connection

## 🚢 Deployment to Ubuntu Server

See **DEPLOYMENT.md** for detailed production deployment instructions including:
- Nginx reverse proxy setup
- Systemd service configuration
- SSL certificate installation
- Performance tuning
- Monitoring and logging

## 🔧 Development

### Adding New Features

```python
# Example: Add a batch processing endpoint
@app.route("/batch", methods=["POST"])
def batch_caption():
    urls = request.get_json().get("urls", [])
    results = []
    for url in urls:
        image = download_image(url)
        if image:
            caption = generate_caption(image)
            results.append({"url": url, "caption": caption})
    return jsonify({"results": results})
```

### Testing Locally

```bash
# Run the app
python app.py

# Test health endpoint
curl http://127.0.0.1:5000/health

# Test caption endpoint
curl -X POST http://127.0.0.1:5000/caption \
  -H "Content-Type: application/json" \
  -d '{"url":"https://images.unsplash.com/photo-1506748686214-e9df14d4d9d0"}'
```

## 📚 Learning Resources

- **Flask Tutorial**: https://flask.palletsprojects.com/tutorial/
- **PyTorch Docs**: https://pytorch.org/docs/stable/index.html
- **Transformers Guide**: https://huggingface.co/docs/transformers/
- **Python Basics**: https://docs.python.org/3/tutorial/

## 🤝 Contributing

This is an educational project! Contributions welcome:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

Ideas for improvements:
- Add image upload (not just URLs)
- Support multiple languages
- Add caching for faster responses
- Create batch processing mode
- Add image classification alongside captioning

## 📝 License

MIT License - feel free to use this project for learning and teaching!

## 🙏 Acknowledgments

- **cnmoro** for the nano-image-captioning model
- **Hugging Face** for the Transformers library
- **Flask** team for the web framework
- All the teachers and students using this for learning!

## 📞 Support

Having issues? Check:
1. This README
2. QUICK_START.md for students
3. DEPLOYMENT.md for server setup
4. Create an issue on GitHub

---

**Made with ❤️ for education and learning**

*Last updated: May 2026*
