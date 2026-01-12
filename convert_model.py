"""
Convert YOLO11 model to TensorFlow.js format for browser deployment.

Requirements:
    pip install ultralytics tensorflowjs

Usage:
    python convert_model.py
"""

from ultralytics import YOLO
import os

def convert_yolo_to_tfjs():
    """Convert YOLO11 .pt model to TensorFlow.js format."""
    
    model_path = 'best_m_200.pt'
    output_dir = 'model'
    
    if not os.path.exists(model_path):
        print(f"Error: Model file '{model_path}' not found!")
        return False
    
    print(f"Loading YOLO11 model from {model_path}...")
    try:
        # Load the YOLO11 model
        model = YOLO(model_path)
        
        print("Exporting model to TensorFlow.js format...")
        # Export to TensorFlow.js format
        # This will create a 'model' directory with model.json and weight shards
        model.export(
            format='tfjs',
            imgsz=640,  # Input image size
            optimize=False  # Set to True for optimization (may take longer)
        )
        
        # The export creates files in a directory, let's check what was created
        print("\nModel conversion completed!")
        print(f"TensorFlow.js model files should be in the current directory.")
        print("\nNext steps:")
        print("1. Look for a directory with 'model.json' and weight files")
        print("2. Move those files to a 'model' folder in your project")
        print("3. Update the model path in index.html if needed")
        
        return True
        
    except Exception as e:
        print(f"Error during conversion: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure you have installed: pip install ultralytics tensorflowjs")
        print("2. Ensure the model file is a valid YOLO11 model")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("YOLO11 to TensorFlow.js Converter")
    print("=" * 60)
    print()
    
    success = convert_yolo_to_tfjs()
    
    if success:
        print("\n✓ Conversion successful!")
    else:
        print("\n✗ Conversion failed. Please check the error messages above.")


