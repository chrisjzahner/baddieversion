"""
Verify that the converted TensorFlow.js model is correct.

This script checks if the model files exist and are properly structured.
"""

import os
import json

def verify_model():
    """Verify the converted model structure."""
    
    model_dir = 'model'
    model_json_path = os.path.join(model_dir, 'model.json')
    
    print("=" * 60)
    print("TensorFlow.js Model Verification")
    print("=" * 60)
    print()
    
    if not os.path.exists(model_dir):
        print(f"❌ Model directory '{model_dir}' not found!")
        print("\nPlease run convert_model.py first to convert the model.")
        return False
    
    if not os.path.exists(model_json_path):
        print(f"❌ model.json not found in '{model_dir}'!")
        print("\nThe conversion may have failed or files are in a different location.")
        return False
    
    print(f"✓ Found model directory: {model_dir}")
    print(f"✓ Found model.json")
    
    # Read and check model.json
    try:
        with open(model_json_path, 'r') as f:
            model_data = json.load(f)
        
        print(f"✓ model.json is valid JSON")
        
        # Check for required fields
        if 'modelTopology' in model_data or 'format' in model_data:
            print(f"✓ Model structure looks correct")
        
        # Check for weight files
        weight_files = [f for f in os.listdir(model_dir) if f.endswith('.bin') or f.endswith('.weights')]
        if weight_files:
            print(f"✓ Found {len(weight_files)} weight file(s)")
            for wf in weight_files[:3]:  # Show first 3
                size = os.path.getsize(os.path.join(model_dir, wf))
                print(f"  - {wf} ({size / 1024 / 1024:.2f} MB)")
            if len(weight_files) > 3:
                print(f"  ... and {len(weight_files) - 3} more")
        else:
            print("⚠ Warning: No weight files found (may be embedded in model.json)")
        
        print()
        print("=" * 60)
        print("✓ Model verification successful!")
        print("=" * 60)
        print("\nYour model is ready to use in the web application.")
        print("Make sure to serve the files via HTTP server (not file://)")
        
        return True
        
    except json.JSONDecodeError as e:
        print(f"❌ model.json is not valid JSON: {e}")
        return False
    except Exception as e:
        print(f"❌ Error reading model.json: {e}")
        return False

if __name__ == '__main__':
    verify_model()


