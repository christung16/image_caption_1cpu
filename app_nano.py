"""
Image Captioning Web Application - Nano Edition (Local Model)
A lightweight Flask app optimized for low-resource servers (1 CPU, 1GB RAM)
Uses nano-image-captioning model (only 10.1M parameters!) loaded from local directory
Perfect for teaching Python basics to secondary students!

Educational Concepts Covered:
- Flask web framework
- Image processing with PIL
- AI/ML model inference
- HTTP requests and responses
- Error handling
- Memory-efficient programming
- Loading models from local files
"""

# Step 1: Import the libraries we need
# These are like tools in a toolbox - each one helps us do different things
from flask import Flask, render_template, request, jsonify, send_from_directory
from PIL import Image  # PIL = Python Imaging Library (for working with images)
import requests  # For downloading images from URLs
from io import BytesIO  # For handling image data in memory
import torch  # PyTorch - the AI framework
from transformers import AutoTokenizer, AutoImageProcessor, VisionEncoderDecoderModel
import warnings
import os

# Ignore warnings to keep console output clean
warnings.filterwarnings("ignore")

# Step 2: Create our Flask application
# Think of Flask as the foundation of our website
app = Flask(__name__)

# Step 3: Configure for low-memory environment and local model
# These settings help our app run efficiently on servers with limited RAM
print("=" * 70)
print("🚀 NANO IMAGE CAPTIONING - Optimized for Low-Resource Servers")
print("=" * 70)
print("\nServer Requirements:")
print("  ✓ CPU: 1 core")
print("  ✓ RAM: 1GB")
print("  ✓ Model Size: ~40MB (10.1M parameters)")
print("  ✓ Memory Usage: ~200-300MB when running")
print("\n" + "=" * 70)

# Step 4: Define the local model path and images directory
# The model files are stored locally, so no internet download needed!
# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOCAL_MODEL_PATH = os.path.join(SCRIPT_DIR, "nano-image-captioning")
IMAGES_DIR = os.path.join(SCRIPT_DIR, "images")

print(f"\n📂 Using LOCAL model from: {LOCAL_MODEL_PATH}")
print("   (No internet download required!)")
print(f"\n📂 Local images directory: {IMAGES_DIR}")
print("   (Place image files here to use them directly)")

# Step 5: Load the lightweight AI model from local directory
print("\n📦 Loading nano-image-captioning model from local files...")
print("This is a very small model designed for low-resource environments!\n")

# Global variables to store our AI model components
model = None
tokenizer = None
image_processor = None
device = "cpu"  # We only use CPU (no GPU needed!)

try:
    # Check if local model directory exists
    if not os.path.exists(LOCAL_MODEL_PATH):
        raise FileNotFoundError(
            f"Local model directory not found at: {LOCAL_MODEL_PATH}\n"
            f"Please ensure the nano-image-captioning folder is in the same directory as app.py"
        )

    print(f"✓ Found local model directory")
    print(f"  Path: {LOCAL_MODEL_PATH}")
    print(f"  Loading model components...\n")

    # Load the image processor (converts images to format the model understands)
    print("  → Loading image processor from local files...")
    image_processor = AutoImageProcessor.from_pretrained(LOCAL_MODEL_PATH)

    # Load the tokenizer (converts text to/from numbers)
    print("  → Loading tokenizer from local files...")
    tokenizer = AutoTokenizer.from_pretrained(LOCAL_MODEL_PATH)

    # Load the actual AI model from local files
    print("  → Loading model weights from local files...")
    model = VisionEncoderDecoderModel.from_pretrained(
        LOCAL_MODEL_PATH,
        torch_dtype=torch.float32,  # Use regular precision (not mixed)
        low_cpu_mem_usage=True,  # Optimize for low memory
    )

    # Move model to CPU and set to evaluation mode (not training)
    model = model.to(device)
    model.eval()  # Evaluation mode uses less memory

    print("\n" + "=" * 70)
    print("✅ MODEL LOADED SUCCESSFULLY FROM LOCAL FILES!")
    print("=" * 70)
    print(f"\n📊 Model Statistics:")
    print(f"  • Device: {device.upper()}")
    print(f"  • Parameters: 10.1 Million")
    print(f"  • Model Type: Vision-Language (Image → Text)")
    print(f"  • Model Source: Local directory (offline)")
    print(f"  • Optimized for: Low-resource environments")
    print("\n" + "=" * 70 + "\n")

except FileNotFoundError as e:
    print("\n" + "=" * 70)
    print("❌ ERROR: Local model directory not found!")
    print("=" * 70)
    print(f"\n{e}")
    print("\n🔍 Setup Instructions:")
    print("1. Download the model using git lfs:")
    print("   git lfs clone https://huggingface.co/cnmoro/nano-image-captioning")
    print("\n2. Place the 'nano-image-captioning' folder in:")
    print(f"   {SCRIPT_DIR}/")
    print("\n3. Run this app again:")
    print("   python app.py")
    print("\n" + "=" * 70)
    exit(1)

except Exception as e:
    print("\n" + "=" * 70)
    print("❌ ERROR: Could not load the nano-image-captioning model!")
    print("=" * 70)
    print("\n🔍 Troubleshooting Steps:")
    print("1. Verify the model files exist:")
    print(f"   ls {LOCAL_MODEL_PATH}/")
    print("   (Should contain: config.json, model.safetensors, etc.)")
    print("\n2. Ensure you have at least 500MB free RAM")
    print("\n3. Verify Python packages are installed:")
    print("   pip install transformers torch pillow requests flask")
    print(f"\n📝 Error Details:\n{e}")
    print("\n" + "=" * 70)
    exit(1)


def download_image(url):
    """
    Download an image from a URL and return it as a PIL Image object.

    This function demonstrates:
    - Making HTTP requests
    - Error handling with try/except
    - Image processing
    - Type conversion

    Args:
        url (str): The web address of the image to download

    Returns:
        PIL.Image: The downloaded image, or None if download failed

    Educational Note:
        This is an example of a "function" - a reusable block of code
        that performs a specific task. Functions help keep code organized!
    """
    try:
        # Send an HTTP GET request to download the image
        # timeout=10 means we'll wait max 10 seconds
        print(f"📥 Downloading image from: {url}")
        response = requests.get(url, timeout=10)

        # Check if the request was successful (status code 200 = OK)
        response.raise_for_status()

        # Convert the raw bytes into an image object
        # BytesIO creates a file-like object in memory (no disk writes!)
        image = Image.open(BytesIO(response.content))

        # Ensure image is in RGB format (some images might be grayscale or RGBA)
        if image.mode != "RGB":
            print(f"  → Converting from {image.mode} to RGB")
            image = image.convert("RGB")

        print(f"  ✓ Downloaded image: {image.size[0]}x{image.size[1]} pixels")
        return image

    except requests.exceptions.Timeout:
        print("  ✗ Error: Request timed out (took more than 10 seconds)")
        return None
    except requests.exceptions.RequestException as e:
        print(f"  ✗ Error downloading image: {e}")
        return None
    except Exception as e:
        print(f"  ✗ Unexpected error: {e}")
        return None


def load_local_image(filename):
    """
    Load an image from the local images directory.

    This function demonstrates:
    - Working with local file system
    - Path manipulation
    - Error handling
    - Image processing

    Args:
        filename (str): The name of the image file in the images directory

    Returns:
        PIL.Image: The loaded image, or None if loading failed

    Educational Note:
        This allows you to use images stored locally without needing
        to download them from the internet every time!
    """
    try:
        # Construct the full path to the image file
        image_path = os.path.join(IMAGES_DIR, filename)
        
        print(f"📂 Loading local image: {filename}")
        print(f"  → Full path: {image_path}")
        
        # Check if the file exists
        if not os.path.exists(image_path):
            print(f"  ✗ Error: File not found at {image_path}")
            return None
        
        # Open the image file
        image = Image.open(image_path)
        
        # Ensure image is in RGB format (some images might be grayscale or RGBA)
        if image.mode != "RGB":
            print(f"  → Converting from {image.mode} to RGB")
            image = image.convert("RGB")
        
        print(f"  ✓ Loaded image: {image.size[0]}x{image.size[1]} pixels")
        return image
    
    except Exception as e:
        print(f"  ✗ Error loading local image: {e}")
        return None


def generate_caption(image):
    """
    Generate a caption for an image using the nano AI model.

    This function demonstrates:
    - AI model inference
    - Tensor operations (PyTorch)
    - Text generation
    - Memory-efficient processing

    Args:
        image (PIL.Image): The image to caption

    Returns:
        str: The generated caption text

    Educational Note:
        This is where the "AI magic" happens! The model looks at the image
        and generates a human-readable description of what it sees.
    """
    try:
        print("🤖 Generating caption with AI model...")

        # Step 1: Preprocess the image
        # Convert the image into numbers (pixel values) that the model can understand
        print("  → Preprocessing image...")
        pixel_values = image_processor(image, return_tensors="pt").pixel_values

        # Move pixel values to the same device as the model (CPU in our case)
        pixel_values = pixel_values.to(device)

        # Step 2: Generate caption using the model
        # This is where the AI actually "thinks" about what's in the image
        print("  → Running AI inference...")
        with torch.no_grad():  # Don't track gradients (saves memory!)
            # Generate output tokens (numbers representing words)
            # Using settings suggested by the model creator
            generated_ids = model.generate(
                pixel_values,
                temperature=0.7,  # Randomness in generation (0.7 = somewhat creative)
                top_p=0.8,  # Nucleus sampling threshold
                top_k=50,  # Consider top 50 tokens at each step
                num_beams=3,  # Use 3 beams for beam search (1 = faster, 3 = better quality)
            )

        # Step 3: Decode the output tokens back into text
        print("  → Decoding caption...")
        caption = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]

        # Clean up the caption (remove extra whitespace)
        caption = caption.strip()

        print(f'  ✓ Generated caption: "{caption}"')
        return caption

    except Exception as e:
        error_msg = f"Error during caption generation: {e}"
        print(f"  ✗ {error_msg}")
        return "Sorry, I couldn't generate a caption for this image. Please try another one."


# Step 6: Define our web routes (URL endpoints)
# Routes are like different pages on a website


@app.route("/")
def home():
    """
    Home page route - displays the main interface.

    This is what users see when they visit http://yourserver.com/

    Educational Note:
        The @app.route("/") decorator tells Flask that this function
        should run when someone visits the root URL of our website.
    """
    return render_template("index.html")


@app.route("/caption", methods=["POST"])
def caption():
    """
    Caption generation endpoint - handles image captioning requests.

    This endpoint:
    1. Receives an image URL or local filename from the user
    2. Downloads/loads the image
    3. Generates a caption using AI
    4. Returns the result as JSON

    Educational Note:
        This is an API endpoint. It doesn't return HTML, but rather
        JSON data that JavaScript can use to update the page dynamically.
        Now supports both remote URLs and local files!
        
        Supported formats:
        - URL: {"url": "https://example.com/image.jpg"}
        - Local file: {"url": "file://cat.jpeg"} or {"file": "cat.jpeg"}
    """
    try:
        # Get the JSON data sent by the user's browser
        data = request.get_json()
        image_url = data.get("url", "")
        local_file = data.get("file", "")

        # Check if the URL is a file:// URL and convert it to local file
        if image_url and image_url.startswith("file://"):
            # Extract the filename from file:// URL
            local_file = image_url[7:]  # Remove "file://" prefix
            image_url = ""  # Clear the URL since we're using local file
            print(f"  → Detected file:// URL, converting to local file: {local_file}")

        # Validate that either a URL or local file was provided
        if not image_url and not local_file:
            return jsonify(
                {"success": False, "error": "Please provide an image URL or local filename"}
            ), 400  # 400 = Bad Request

        # Log the request
        print("\n" + "=" * 70)
        print(f"📸 New Caption Request")
        print("=" * 70)

        # Step 1: Load the image (from URL or local file)
        if local_file:
            # Load from local images directory
            image = load_local_image(local_file)
            image_source = f"local file: {local_file}"
        else:
            # Download from URL
            image = download_image(image_url)
            image_source = f"URL: {image_url}"

        if image is None:
            error_msg = f"Failed to load image from {image_source}. Please check and try again."
            return jsonify(
                {
                    "success": False,
                    "error": error_msg,
                }
            ), 400

        # Step 2: Generate the caption using AI
        caption_text = generate_caption(image)

        # Step 3: Return the result as JSON
        print("=" * 70)
        print("✅ Request completed successfully!\n")

        result = {
            "success": True,
            "caption": caption_text,
        }
        
        # Include the appropriate source in the response
        if local_file:
            result["local_file"] = local_file
            # Provide an HTTP URL for the browser to display the image
            result["image_url"] = f"/images/{local_file}"
        else:
            result["image_url"] = image_url

        return jsonify(result)

    except Exception as e:
        # If anything goes wrong, log it and return an error message
        print(f"\n❌ Error processing request: {e}\n")
        return jsonify(
            {
                "success": False,
                "error": "An unexpected error occurred. Please try again.",
            }
        ), 500  # 500 = Internal Server Error


@app.route("/health")
def health():
    """
    Health check endpoint - for monitoring server status.

    This is useful for:
    - Checking if the server is running
    - Monitoring in production
    - Load balancer health checks
    """
    return jsonify(
        {
            "status": "healthy",
            "model": "nano-image-captioning",
            "model_source": "local",
            "model_path": LOCAL_MODEL_PATH,
            "device": device,
            "memory_optimized": True,
        }
    )


@app.route("/list-images")
def list_images():
    """
    List all available images in the local images directory.
    
    This endpoint:
    - Scans the images directory
    - Returns a list of image files
    - Supports common image formats (jpg, jpeg, png, gif, bmp, webp)
    
    Educational Note:
        This helps users discover which local images they can use
        without needing to check the file system manually.
    """
    try:
        # Create images directory if it doesn't exist
        if not os.path.exists(IMAGES_DIR):
            os.makedirs(IMAGES_DIR)
            return jsonify(
                {
                    "success": True,
                    "images": [],
                    "message": "Images directory created. No images found yet."
                }
            )
        
        # List of supported image extensions
        supported_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}
        
        # Get all files in the images directory
        all_files = os.listdir(IMAGES_DIR)
        
        # Filter for image files only
        image_files = [
            f for f in all_files
            if os.path.isfile(os.path.join(IMAGES_DIR, f)) and
            os.path.splitext(f)[1].lower() in supported_extensions
        ]
        
        # Sort alphabetically for consistent ordering
        image_files.sort()
        
        return jsonify(
            {
                "success": True,
                "images": image_files,
                "count": len(image_files),
                "directory": IMAGES_DIR
            }
        )
    
    except Exception as e:
        return jsonify(
            {
                "success": False,
                "error": f"Failed to list images: {str(e)}"
            }
        ), 500


@app.route("/images/<filename>")
def serve_image(filename):
    """
    Serve images from the local images directory.
    
    This endpoint allows the browser to display local images by serving them via HTTP.
    Without this, browsers cannot display file:// URLs due to security restrictions.
    
    Args:
        filename (str): The name of the image file to serve
    
    Returns:
        The image file or a 404 error if not found
    
    Educational Note:
        This demonstrates how to serve static files in Flask.
        The send_from_directory function safely serves files from a specific folder.
    """
    try:
        return send_from_directory(IMAGES_DIR, filename)
    except FileNotFoundError:
        return jsonify(
            {
                "success": False,
                "error": f"Image '{filename}' not found in images directory"
            }
        ), 404


# Step 7: Run the application
if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("🌐 STARTING WEB SERVER")
    print("=" * 70)
    print("\n📍 Server will be available at:")
    print("   → Local:    http://127.0.0.1:5000")
    print("   → Network:  http://0.0.0.0:5000")
    print("\n💡 Tips:")
    print("   • Press Ctrl+C to stop the server")
    print("   • Test it by opening the URL in your browser")
    print("   • Health check: http://127.0.0.1:5000/health")
    print("\n🔥 Using LOCAL model - no internet required!")
    print(f"   Model location: {LOCAL_MODEL_PATH}")
    print("\n" + "=" * 70 + "\n")

    # Start the Flask development server
    #
    # Parameters explained:
    # - debug=False: Disable debug mode for production (uses less memory)
    # - host="0.0.0.0": Listen on all network interfaces (accessible from other devices)
    # - port=5000: Use port 5000 (default Flask port)
    # - threaded=True: Handle multiple requests concurrently
    app.run(
        debug=False,  # Set to True for development (shows detailed errors)
        host="0.0.0.0",  # Accessible from network (not just localhost)
        port=5500,  # Port number
        threaded=True,  # Enable threading for concurrent requests
    )
