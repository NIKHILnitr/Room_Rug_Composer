#!/usr/bin/env python3
"""
Basic Test Script for Rug Placement

This script tests basic image loading and processing without heavy dependencies.
Run this first to ensure your environment is working.
"""

import os
import sys

def test_basic_imports():
    """Test basic Python imports"""
    print("Testing basic imports...")
    
    try:
        import cv2
        print(f"✅ OpenCV imported successfully (version: {cv2.__version__})")
    except ImportError as e:
        print(f"❌ OpenCV import failed: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✅ NumPy imported successfully (version: {np.__version__})")
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    
    try:
        from PIL import Image
        print(f"✅ PIL/Pillow imported successfully")
    except ImportError as e:
        print(f"❌ PIL/Pillow import failed: {e}")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print(f"✅ Matplotlib imported successfully")
    except ImportError as e:
        print(f"❌ Matplotlib import failed: {e}")
        return False
    
    return True

def test_image_files():
    """Test if required image files exist"""
    print("\nTesting image files...")
    
    required_files = [
        "LivingRoom1.jpeg",
        "DiningRoom1.jpeg", 
        "rug1.jpg",
        "rug3.jpg"
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            file_size = os.path.getsize(file) / (1024 * 1024)  # MB
            print(f"✅ {file} found ({file_size:.1f} MB)")
        else:
            print(f"❌ {file} not found")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n⚠️  Missing files: {', '.join(missing_files)}")
        return False
    
    return True

def test_image_loading():
    """Test if images can be loaded and processed"""
    print("\nTesting image loading...")
    
    try:
        # Test loading room image
        import cv2
        room = cv2.imread("LivingRoom1.jpeg")
        if room is not None:
            h, w = room.shape[:2]
            print(f"✅ LivingRoom1.jpeg loaded successfully ({w}x{h})")
        else:
            print("❌ Failed to load LivingRoom1.jpeg")
            return False
        
        # Test loading rug image
        rug = cv2.imread("rug1.jpg")
        if rug is not None:
            h, w = rug.shape[:2]
            print(f"✅ rug1.jpg loaded successfully ({w}x{h})")
        else:
            print("❌ Failed to load rug1.jpg")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error loading images: {e}")
        return False

def test_basic_processing():
    """Test basic image processing operations"""
    print("\nTesting basic image processing...")
    
    try:
        import cv2
        import numpy as np
        
        # Load image
        room = cv2.imread("LivingRoom1.jpeg")
        room_rgb = cv2.cvtColor(room, cv2.COLOR_BGR2RGB)
        
        # Create simple floor mask
        h, w = room_rgb.shape[:2]
        floor_mask = np.zeros((h, w), dtype=np.uint8)
        floor_start = int(h * 0.6)
        floor_mask[floor_start:, :] = 255
        
        # Test contour detection
        contours, _ = cv2.findContours(floor_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if contours:
            largest_contour = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(largest_contour)
            print(f"✅ Floor detection successful (area: {area:.0f} pixels)")
        else:
            print("❌ No contours detected in floor mask")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error in basic processing: {e}")
        return False

def test_optional_dependencies():
    """Test optional dependencies"""
    print("\nTesting optional dependencies...")
    
    # Test rembg (background removal)
    try:
        from rembg import remove
        print("✅ rembg available for background removal")
    except ImportError:
        print("⚠️  rembg not available - background removal will not work")
        print("   Install with: pip install rembg")
    
    # Test SAM (segmentation)
    try:
        from segment_anything import SamPredictor, sam_model_registry
        print("✅ segment-anything available for advanced segmentation")
    except ImportError:
        print("⚠️  segment-anything not available - will use simplified floor detection")
        print("   Install with: pip install segment-anything")
    
    # Test PyTorch
    try:
        import torch
        print(f"✅ PyTorch available (version: {torch.__version__})")
    except ImportError:
        print("⚠️  PyTorch not available - some features may not work")
        print("   Install with: pip install torch torchvision")

def main():
    """Main test function"""
    print("=" * 60)
    print("BASIC TESTING FOR RUG PLACEMENT SYSTEM")
    print("=" * 60)
    
    # Run tests
    tests = [
        ("Basic Imports", test_basic_imports),
        ("Image Files", test_image_files),
        ("Image Loading", test_image_loading),
        ("Basic Processing", test_basic_processing),
        ("Optional Dependencies", test_optional_dependencies)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ {test_name} failed")
        except Exception as e:
            print(f"❌ {test_name} failed with error: {e}")
    
    # Summary
    print("\n" + "=" * 60)
    print(f"TEST SUMMARY: {passed}/{total} tests passed")
    print("=" * 60)
    
    if passed == total:
        print("🎉 All basic tests passed! Your environment is ready.")
        print("You can now run:")
        print("  python demo_notebook.py")
        print("  python rug_placement.py --batch")
    elif passed >= 3:
        print("⚠️  Some tests passed. You can try running the demo with limited functionality.")
        print("Install missing dependencies for full functionality.")
    else:
        print("❌ Many tests failed. Please check your Python environment and dependencies.")
    
    print("\nFor help, see README.md")

if __name__ == "__main__":
    main()

