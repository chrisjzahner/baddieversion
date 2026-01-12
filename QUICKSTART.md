# Quick Start Guide

## Step 1: Convert Your Model

```bash
# Install dependencies
pip install ultralytics tensorflowjs

# Convert the model
python convert_model.py
```

After conversion, you should see model files. Move them to a `model` folder:
```bash
mkdir model
# Move the exported files here (model.json and .bin files)
```

## Step 2: Start a Web Server

**Python:**
```bash
python -m http.server 8000
```

**Node.js:**
```bash
npx http-server -p 8000
```

## Step 3: Open in Browser

Navigate to: `http://localhost:8000`

## Step 4: Use the Application

1. Click **"Start Camera"** - Grant camera permissions
2. Click **"Start Detection"** - Begin real-time detection
3. View detections with bounding boxes and confidence scores

## Important Notes

### Class ID Mapping
The code assumes **class 0 = "drowning"**. If your model uses different class IDs:
- Open `index.html`
- Find the line: `const isDrowning = classId === 0;`
- Change `0` to your drowning class ID

### Model Output Format
If detections aren't showing correctly:
1. Open browser console (F12)
2. Check the "Prediction shape" logs
3. Adjust the postprocessing function in `index.html` if needed

### iOS Camera Access
- iOS requires HTTPS for camera access (except localhost)
- For testing on iOS device, use ngrok:
  ```bash
  ngrok http 8000
  ```
- Then access via the ngrok HTTPS URL

## Troubleshooting

**Model not loading?**
- Check that `model/model.json` exists
- Verify files are served via HTTP (not file://)
- Check browser console for errors

**No detections?**
- Lower the confidence threshold in `detectFrame()` function
- Check browser console for prediction shape logs
- Verify your model was trained for the expected input size (640x640)

**Camera not working?**
- Grant browser permissions
- Try a different browser
- On iOS: Use HTTPS (ngrok) or test on desktop first


