# Drowning Detection Web Application

A real-time web application that uses YOLO11 to detect drowning incidents through camera feed (iOS device or webcam).

## Features

- 📹 Real-time camera access (iOS and desktop webcam)
- 🤖 YOLO11 model inference in the browser
- 🎯 Real-time object detection with bounding boxes
- ⚠️ Alert system for drowning detection
- 📊 FPS and detection statistics
- 📱 Mobile-responsive design

## Setup Instructions

### Step 1: Convert the YOLO11 Model

The YOLO11 model (`.pt` file) needs to be converted to TensorFlow.js format to run in the browser.

1. Install required Python packages:
```bash
pip install ultralytics tensorflowjs
```

2. Run the conversion script:
```bash
python convert_model.py
```

3. After conversion, you should see a directory with `model.json` and weight files. Move these files to a `model` folder:
```bash
mkdir model
# Move the exported files to the model directory
# The structure should be:
# model/
#   ├── model.json
#   └── *.bin (weight files)
```

### Step 2: Serve the Application

Due to browser security restrictions (CORS), you need to serve the files through a web server, not just open the HTML file directly.

#### Option A: Using Python (Recommended for quick testing)
```bash
# Python 3
python -m http.server 8000

# Python 2
python -m SimpleHTTPServer 8000
```

Then open: `http://localhost:8000`

#### Option B: Using Node.js
```bash
npx http-server -p 8000
```

#### Option C: Using PHP
```bash
php -S localhost:8000
```

### Step 3: Access the Application

1. Open your browser and navigate to `http://localhost:8000`
2. Click "Start Camera" and grant camera permissions
3. Click "Start Detection" to begin real-time detection

## File Structure

```
baddieversion/
├── best_m_200.pt          # Original YOLO11 model
├── convert_model.py       # Model conversion script
├── index.html            # Main web application
├── model/                # Converted TensorFlow.js model (created after conversion)
│   ├── model.json
│   └── *.bin
└── README.md            # This file
```

## Browser Compatibility

- ✅ Chrome/Edge (desktop and Android)
- ✅ Firefox (desktop and Android)
- ✅ Safari (iOS 11+ and macOS)
- ⚠️ iOS Safari requires HTTPS for camera access (use ngrok or similar for local testing)

## Model Information

- **Model**: YOLO11 (best_m_200.pt)
- **Input Size**: 640x640 pixels
- **Framework**: PyTorch → TensorFlow.js

## Troubleshooting

### Camera Not Working
- Ensure you've granted camera permissions
- On iOS, camera access requires HTTPS (except for localhost)
- Try using a different browser

### Model Not Loading
- Verify the model files are in the `model/` directory
- Check browser console for errors
- Ensure you're serving via HTTP server (not file://)

### Detection Not Working
- Check browser console for errors
- Verify the model was converted correctly
- Ensure TensorFlow.js is loading (check Network tab)

### iOS Specific Issues
- Camera access on iOS requires HTTPS (use ngrok: `ngrok http 8000`)
- Some iOS versions may have restrictions on camera access in PWAs

## Performance Tips

- Lower the detection FPS in `index.html` (change `setInterval(detectFrame, 100)` to a higher value)
- Use a smaller input size if the model supports it
- Consider using WebGL backend for TensorFlow.js (automatic)

## Security Notes

- This application processes video locally in the browser
- No video data is sent to external servers
- Camera permissions are required and handled by the browser

## License

This project is provided as-is for educational and research purposes.


