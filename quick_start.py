#!/usr/bin/env python3
"""
Quick Start Script for Rug Placement

This script provides an easy way to get started with the rug placement system.
It will guide you through the process step by step.
"""

import os
import sys
import subprocess

def print_banner():
    """Print welcome banner"""
    print("=" * 70)
    print("🎨 AI-POWERED RUG PLACEMENT SYSTEM")
    print("=" * 70)
    print("This system automatically places rugs in room images with realistic")
    print("perspective, scaling, and blending.")
    print("=" * 70)

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7 or higher is required.")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def check_image_files():
    """Check if required image files exist"""
    print("\n📁 Checking image files...")
    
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
            print(f"✅ {file} ({file_size:.1f} MB)")
        else:
            print(f"❌ {file} not found")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n⚠️  Missing files: {', '.join(missing_files)}")
        print("Please ensure all image files are in the current directory.")
        return False
    
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    try:
        # Check if requirements.txt exists
        if not os.path.exists("requirements.txt"):
            print("❌ requirements.txt not found")
            return False
        
        # Install dependencies
        print("Installing packages (this may take a few minutes)...")
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully!")
            return True
        else:
            print("❌ Failed to install dependencies:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def run_basic_test():
    """Run basic functionality test"""
    print("\n🧪 Running basic test...")
    
    try:
        result = subprocess.run([
            sys.executable, "test_basic.py"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Basic test completed successfully!")
            return True
        else:
            print("⚠️  Basic test had issues:")
            print(result.stdout)
            return False
            
    except Exception as e:
        print(f"❌ Error running basic test: {e}")
        return False

def show_menu():
    """Show main menu"""
    print("\n" + "=" * 50)
    print("MAIN MENU")
    print("=" * 50)
    print("1. Run Demo (Recommended for first time)")
    print("2. Process Single Combination")
    print("3. Process All Combinations")
    print("4. Run Basic Test")
    print("5. View Help")
    print("6. Exit")
    print("=" * 50)

def run_demo():
    """Run the demo script"""
    print("\n🎬 Starting demo...")
    
    try:
        result = subprocess.run([
            sys.executable, "demo_notebook.py"
        ])
        
        if result.returncode == 0:
            print("✅ Demo completed successfully!")
        else:
            print("⚠️  Demo had issues")
            
    except Exception as e:
        print(f"❌ Error running demo: {e}")

def process_single():
    """Process a single room-rug combination"""
    print("\n🖼️  Single Combination Processing")
    print("-" * 40)
    
    # Show available options
    room_images = ["LivingRoom1.jpeg", "DiningRoom1.jpeg"]
    rug_images = ["rug1.jpg", "rug3.jpg"]
    
    print("Available rooms:")
    for i, room in enumerate(room_images, 1):
        print(f"  {i}. {room}")
    
    print("\nAvailable rugs:")
    for i, rug in enumerate(rug_images, 1):
        print(f"  {i}. {rug}")
    
    try:
        room_choice = int(input("\nSelect room (1-2): ")) - 1
        rug_choice = int(input("Select rug (1-2): ")) - 1
        
        if 0 <= room_choice < len(room_images) and 0 <= rug_choice < len(rug_images):
            room = room_images[room_choice]
            rug = rug_images[rug_choice]
            
            print(f"\nProcessing: {room} + {rug}")
            
            result = subprocess.run([
                sys.executable, "rug_placement.py", "--room", room, "--rug", rug
            ])
            
            if result.returncode == 0:
                print("✅ Processing completed successfully!")
            else:
                print("⚠️  Processing had issues")
        else:
            print("❌ Invalid selection")
            
    except ValueError:
        print("❌ Please enter valid numbers")
    except Exception as e:
        print(f"❌ Error: {e}")

def process_all():
    """Process all room-rug combinations"""
    print("\n🔄 Processing all combinations...")
    
    try:
        result = subprocess.run([
            sys.executable, "rug_placement.py", "--batch"
        ])
        
        if result.returncode == 0:
            print("✅ All combinations processed successfully!")
        else:
            print("⚠️  Processing had issues")
            
    except Exception as e:
        print(f"❌ Error processing all combinations: {e}")

def show_help():
    """Show help information"""
    print("\n" + "=" * 60)
    print("HELP & TROUBLESHOOTING")
    print("=" * 60)
    
    print("\n📚 Quick Start Guide:")
    print("1. Ensure all image files are in the current directory")
    print("2. Install dependencies: pip install -r requirements.txt")
    print("3. Run the demo: python demo_notebook.py")
    
    print("\n🔧 Common Commands:")
    print("  python demo_notebook.py          # Run interactive demo")
    print("  python rug_placement.py --batch # Process all combinations")
    print("  python test_basic.py            # Run basic tests")
    
    print("\n⚠️  Troubleshooting:")
    print("- If you get import errors, run: pip install -r requirements.txt")
    print("- If images don't load, check file paths and permissions")
    print("- For memory issues, close other applications")
    
    print("\n📖 For detailed information, see README.md")
    print("=" * 60)

def main():
    """Main function"""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check image files
    if not check_image_files():
        print("\n❌ Cannot proceed without required image files.")
        return
    
    # Check if dependencies are installed
    try:
        import cv2
        import numpy as np
        from PIL import Image
        print("✅ Basic dependencies available")
    except ImportError:
        print("\n📦 Basic dependencies not found. Installing...")
        if not install_dependencies():
            print("\n❌ Failed to install dependencies. Please install manually:")
            print("pip install opencv-python pillow numpy matplotlib")
            return
    
    # Run basic test
    if not run_basic_test():
        print("\n⚠️  Basic test had issues, but you can try running the demo.")
    
    # Main menu loop
    while True:
        show_menu()
        
        try:
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == "1":
                run_demo()
            elif choice == "2":
                process_single()
            elif choice == "3":
                process_all()
            elif choice == "4":
                run_basic_test()
            elif choice == "5":
                show_help()
            elif choice == "6":
                print("\n👋 Goodbye! Thanks for using the Rug Placement System!")
                break
            else:
                print("❌ Invalid choice. Please enter 1-6.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for using the Rug Placement System!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()

