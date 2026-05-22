# Images Directory

This directory is used to store local image files that can be captioned by the application.

## How to Use Local Images

1. **Place your image files in this directory**
   - Supported formats: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.webp`
   - Example: `images/my_photo.jpg`

2. **Use the API with local files**
   
   **Method 1: Using curl**
   ```bash
   curl -X POST http://localhost:5500/caption \
     -H "Content-Type: application/json" \
     -d '{"file": "my_photo.jpg"}'
   ```

   **Method 2: Using Python**
   ```python
   import requests
   
   response = requests.post(
       'http://localhost:5500/caption',
       json={'file': 'my_photo.jpg'}
   )
   print(response.json())
   ```

3. **List available images**
   ```bash
   curl http://localhost:5500/list-images
   ```

## API Endpoints

### `/caption` - Generate a caption
- **Method**: POST
- **Body (JSON)**:
  - For URL: `{"url": "https://example.com/image.jpg"}`
  - For local file: `{"file": "my_photo.jpg"}`
- **Response**: 
  ```json
  {
    "success": true,
    "caption": "a dog sitting on a beach",
    "local_file": "my_photo.jpg"
  }
  ```

### `/list-images` - List local images
- **Method**: GET
- **Response**:
  ```json
  {
    "success": true,
    "images": ["my_photo.jpg", "another_image.png"],
    "count": 2,
    "directory": "/path/to/images"
  }
  ```

## Examples

Place some test images here to try the captioning feature:
- Family photos
- Vacation pictures
- Screenshots
- Downloaded images from the web

The application will automatically detect and list all supported image files in this directory.
