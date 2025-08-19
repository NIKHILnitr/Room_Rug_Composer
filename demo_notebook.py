#!/usr/bin/env python3
"""
AI-Powered Rug Placement Demo Script

This script demonstrates the core functionality of placing rugs in room images.
Run this script to see the rug placement process step by step.

Author: AI Assistant
Date: 2024
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import os
from rembg import remove

def main():
    """Main demonstration function"""
    print("=" * 60)
    print("AI-POWERED RUG PLACEMENT DEMO")
    print("=" * 60)
    
    # Step 1: Test background removal
    print("\nSTEP 1: Testing Background Removal")
    print("-" * 40)
    
    try:
        rug1_no_bg = remove_background_simple("rug1.jpg")
        if rug1_no_bg:
            print("✅ Background removal successful!")
            display_comparison("rug1.jpg", rug1_no_bg, "Original Rug", "Rug without Background")
        else:
            print("❌ Background removal failed!")
            return
    except Exception as e:
        print(f"❌ Error in background removal: {e}")
        return
    
    # Step 2: Test floor detection
    print("\nSTEP 2: Testing Floor Detection")
    print("-" * 40)
    
    try:
        floor_mask, room1 = detect_floor_simple("LivingRoom1.jpeg")
        if floor_mask is not None:
            print("✅ Floor detection successful!")
            display_floor_detection(room1, floor_mask)
        else:
            print("❌ Floor detection failed!")
            return
    except Exception as e:
        print(f"❌ Error in floor detection: {e}")
        return
    
    # Step 3: Test rug placement
    print("\nSTEP 3: Testing Rug Placement")
    print("-" * 40)
    
    try:
        composite = place_rug_simple(rug1_no_bg, floor_mask, room1)
        if composite is not None:
            print("✅ Rug placement successful!")
            display_rug_placement(room1, rug1_no_bg, composite)
            
            # Save result
            save_result(composite, "LivingRoom1.jpeg", "rug1.jpg")
        else:
            print("❌ Rug placement failed!")
            return
    except Exception as e:
        print(f"❌ Error in rug placement: {e}")
        return
    
    # Step 4: Process all combinations
    print("\nSTEP 4: Processing All Combinations")
    print("-" * 40)
    
    process_all_combinations()
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETED SUCCESSFULLY!")
    print("=" * 60)

def remove_background_alternative(image_path):
    """Alternative background removal using improved color-based masking"""
    try:
        # Load image
        img = cv2.imread(image_path)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Convert to HSV for better color segmentation
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        
        # Create multiple masks for different color ranges
        masks = []
        
        # Mask 1: Non-white/light backgrounds (more inclusive)
        lower1 = np.array([0, 0, 0])
        upper1 = np.array([180, 255, 230])  # More inclusive for rug3
        mask1 = cv2.inRange(hsv, lower1, upper1)
        masks.append(mask1)
        
        # Mask 2: Specific rug colors (browns, grays, blues, reds)
        # Brown range
        lower_brown = np.array([5, 50, 50])
        upper_brown = np.array([25, 255, 255])
        mask_brown = cv2.inRange(hsv, lower_brown, upper_brown)
        masks.append(mask_brown)
        
        # Gray range
        lower_gray = np.array([0, 0, 50])
        upper_gray = np.array([180, 40, 200])
        mask_gray = cv2.inRange(hsv, lower_gray, upper_gray)
        masks.append(mask_gray)
        
        # Blue range
        lower_blue = np.array([100, 50, 50])
        upper_blue = np.array([130, 255, 255])
        mask_blue = cv2.inRange(hsv, lower_blue, upper_blue)
        masks.append(mask_blue)
        
        # Red range (for rug3 which appears reddish)
        lower_red1 = np.array([0, 50, 50])
        upper_red1 = np.array([10, 255, 255])
        mask_red1 = cv2.inRange(hsv, lower_red1, upper_red1)
        masks.append(mask_red1)
        
        lower_red2 = np.array([170, 50, 50])
        upper_red2 = np.array([180, 255, 255])
        mask_red2 = cv2.inRange(hsv, lower_red2, upper_red2)
        masks.append(mask_red2)
        
        # Combine all masks
        combined_mask = np.zeros_like(mask1)
        for mask in masks:
            combined_mask = cv2.bitwise_or(combined_mask, mask)
        
        # Clean up the mask with better parameters
        kernel = np.ones((5,5), np.uint8)  # Larger kernel for better cleanup
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel)
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_OPEN, kernel)
        
        # Apply mask to create transparent background
        rgba = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2RGBA)
        rgba[:, :, 3] = combined_mask
        
        # Convert back to PIL
        pil_image = Image.fromarray(rgba)
        print(f"✅ Background removed with improved color masking from {image_path}")
        return pil_image
        
    except Exception as e:
        print(f"Error in alternative background removal from {image_path}: {e}")
        return None

def remove_background_very_conservative(image_path):
    """Very conservative background removal that preserves rug details"""
    try:
        input_image = Image.open(image_path)
        
        # Method 1: Try with extremely conservative alpha matting
        try:
            from rembg import remove, new_session
            session = new_session()
            output_image = remove(input_image, session=session, alpha_matting=True, 
                                alpha_matting_foreground_threshold=150,  # Very conservative
                                alpha_matting_background_threshold=100,  # Very conservative
                                alpha_matting_erode_size=2)             # Minimal erosion
            print(f"✅ Background removed with very conservative alpha matting from {image_path}")
            return output_image
        except:
            # Method 2: Try basic removal with minimal processing
            try:
                output_image = remove(input_image)
                print(f"✅ Background removed with basic method from {image_path}")
                return output_image
            except:
                # Method 3: Use the improved color masking
                print(f"⚠️  rembg failed, using improved color masking for {image_path}")
                return remove_background_alternative(image_path)
            
    except Exception as e:
        print(f"Error removing background from {image_path}: {e}")
        return None

def remove_background_conservative_color(image_path):
    """Very conservative color-based background removal that preserves rug details"""
    try:
        img = cv2.imread(image_path)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        lower_light = np.array([0, 0, 238])
        upper_light = np.array([180, 10, 255])
        light_mask = cv2.inRange(hsv, lower_light, upper_light)
        rug_mask = cv2.bitwise_not(light_mask)
        kernel = np.ones((3,3), np.uint8)
        rug_mask = cv2.morphologyEx(rug_mask, cv2.MORPH_CLOSE, kernel)
        _, alpha = cv2.threshold(rug_mask, 230, 255, cv2.THRESH_BINARY)
        alpha = cv2.GaussianBlur(alpha, (3,3), 0)
        rgba = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2RGBA)
        # Zero RGB where transparent to avoid random colors
        transparent = alpha < 5
        rgba[transparent, 0] = 0
        rgba[transparent, 1] = 0
        rgba[transparent, 2] = 0
        rgba[:, :, 3] = alpha
        pil_image = Image.fromarray(rgba)
        print(f"✅ Background removed with conservative color masking from {image_path}")
        return pil_image
    except Exception as e:
        print(f"Error in conservative color background removal from {image_path}: {e}")
        return None

def remove_background_simple(image_path):
    """Remove background from rug image - use conservative color masking"""
    # Use the very conservative color masking approach
    print(f"🎯 Using conservative color masking for {image_path}")
    return remove_background_conservative_color(image_path)

def detect_floor_simple(room_path):
    """Improved floor detection using edge detection and contour analysis"""
    try:
        room = cv2.imread(room_path)
        room_rgb = cv2.cvtColor(room, cv2.COLOR_BGR2RGB)
        h, w = room_rgb.shape[:2]
        
        # Convert to grayscale for processing
        gray = cv2.cvtColor(room, cv2.COLOR_BGR2GRAY)
        
        # Create initial floor mask (bottom portion)
        floor_mask = np.zeros((h, w), dtype=np.uint8)
        floor_start = int(h * 0.65)  # Start from 65% down
        floor_mask[floor_start:, :] = 255
        
        # Use edge detection to find horizontal lines (floor boundaries)
        edges = cv2.Canny(gray, 50, 150)
        
        # Find horizontal lines that might indicate floor boundaries
        lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=100, 
                               minLineLength=w//4, maxLineGap=20)
        
        if lines is not None:
            for line in lines:
                x1, y1, x2, y2 = line[0]
                # Look for horizontal lines (similar y coordinates)
                if abs(y1 - y2) < 20:  # Horizontal line
                    # If line is in the lower portion, it might be a floor boundary
                    if y1 > h * 0.5:
                        # Refine floor mask based on this line
                        floor_mask[y1:, :] = 255
        
        # Clean up the mask
        kernel = np.ones((5,5), np.uint8)
        floor_mask = cv2.morphologyEx(floor_mask, cv2.MORPH_CLOSE, kernel)
        
        # Remove small isolated areas
        floor_mask = cv2.medianBlur(floor_mask, 5)
        
        return floor_mask, room_rgb
    except Exception as e:
        print(f"Error detecting floor in {room_path}: {e}")
        return None, None

def place_rug_simple(rug_no_bg, floor_mask, room_image):
	"""Place rug on floor with simple perspective"""
	try:
		# Convert PIL to numpy
		rug_array = np.array(rug_no_bg)
		
		# Get floor bounds
		contours, _ = cv2.findContours(floor_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
		if not contours:
			return None
		
		# Get largest contour
		floor_contour = max(contours, key=cv2.contourArea)
		x, y, w, h = cv2.boundingRect(floor_contour)
		
		# Size rug to 80% of floor width
		rug_w = int(w * 0.8)
		rug_h = int(h * 0.6)
		rug_resized = cv2.resize(rug_array, (rug_w, rug_h))
		
		# Create composite float32 for stable blending
		composite = room_image.astype(np.float32) / 255.0
		
		# Place rug in center of floor
		rug_x = x + (w - rug_w) // 2
		rug_y = y + h - rug_h
		
		# Blend rug into room
		if rug_resized.shape[2] == 4:  # Has alpha channel
			alpha = (rug_resized[:, :, 3].astype(np.float32) / 255.0)[..., None]
			rug_rgb = (rug_resized[:, :, :3].astype(np.float32) / 255.0)
			roi = composite[rug_y:rug_y+rug_h, rug_x:rug_x+rug_w, :]
			blended = rug_rgb * alpha + roi * (1.0 - alpha)
			composite[rug_y:rug_y+rug_h, rug_x:rug_x+rug_w, :] = blended
		else:
			rug_rgb = rug_resized[:, :, :3].astype(np.float32) / 255.0
			composite[rug_y:rug_y+rug_h, rug_x:rug_x+rug_w, :] = rug_rgb
		
		# Convert back to uint8
		composite = np.clip(composite * 255.0, 0, 255).astype(np.uint8)
		return composite
		
	except Exception as e:
		print(f"Error placing rug: {e}")
		return None

def display_comparison(original_path, processed_image, title1, title2):
    """Display before/after comparison"""
    plt.figure(figsize=(12, 6))
    
    plt.subplot(1, 2, 1)
    plt.imshow(Image.open(original_path))
    plt.title(title1, fontsize=14)
    plt.axis('off')
    
    plt.subplot(1, 2, 2)
    plt.imshow(processed_image)
    plt.title(title2, fontsize=14)
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

def display_floor_detection(room_image, floor_mask):
    """Display floor detection results"""
    plt.figure(figsize=(15, 5))
    
    plt.subplot(1, 3, 1)
    plt.imshow(room_image)
    plt.title("Original Room", fontsize=14)
    plt.axis('off')
    
    plt.subplot(1, 3, 2)
    plt.imshow(floor_mask, cmap='gray')
    plt.title("Floor Mask", fontsize=14)
    plt.axis('off')
    
    plt.subplot(1, 3, 3)
    plt.imshow(room_image)
    plt.imshow(floor_mask, alpha=0.3, cmap='Blues')
    plt.title("Floor Overlay", fontsize=14)
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

def display_rug_placement(original_room, rug_no_bg, composite):
    """Display rug placement results"""
    plt.figure(figsize=(15, 5))
    
    plt.subplot(1, 3, 1)
    plt.imshow(original_room)
    plt.title("Original Room", fontsize=14)
    plt.axis('off')
    
    plt.subplot(1, 3, 2)
    plt.imshow(rug_no_bg)
    plt.title("Rug without Background", fontsize=14)
    plt.axis('off')
    
    plt.subplot(1, 3, 3)
    plt.imshow(composite)
    plt.title("Room with Rug", fontsize=14)
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

def save_result(composite_image, room_name, rug_name):
    """Save the composite image"""
    try:
        os.makedirs("outputs", exist_ok=True)
        
        room_base = os.path.splitext(room_name)[0]
        rug_base = os.path.splitext(rug_name)[0]
        output_path = f"outputs/{room_base}_{rug_base}_demo.jpg"
        
        composite_bgr = cv2.cvtColor(composite_image, cv2.COLOR_RGB2BGR)
        cv2.imwrite(output_path, composite_bgr)
        print(f"✅ Result saved to: {output_path}")
        
    except Exception as e:
        print(f"❌ Error saving result: {e}")

def process_all_combinations():
    """Process all room-rug combinations"""
    room_images = ["LivingRoom1.jpeg", "DiningRoom1.jpeg"]
    rug_images = ["rug1.jpg", "rug3.jpg"]
    
    results = {}
    
    for room in room_images:
        for rug in rug_images:
            if os.path.exists(room) and os.path.exists(rug):
                print(f"\nProcessing: {room} + {rug}")
                
                # Remove background
                rug_no_bg = remove_background_simple(rug)
                if rug_no_bg is None:
                    continue
                
                # Detect floor
                floor_mask, room_img = detect_floor_simple(room)
                if floor_mask is None:
                    continue
                
                # Place rug
                composite = place_rug_simple(rug_no_bg, floor_mask, room_img)
                if composite is not None:
                    results[f"{room}_{rug}"] = composite
                    
                    # Save result
                    room_base = os.path.splitext(room)[0]
                    rug_base = os.path.splitext(rug)[0]
                    output_path = f"outputs/{room_base}_{rug_base}_demo.jpg"
                    composite_bgr = cv2.cvtColor(composite, cv2.COLOR_RGB2BGR)
                    cv2.imwrite(output_path, composite_bgr)
                    print(f"✅ Saved: {output_path}")
    
    print(f"\n✅ Processed {len(results)} combinations successfully!")
    
    # Display all results
    if results:
        display_all_results(results)

def display_all_results(results):
    """Display all composite results"""
    n_results = len(results)
    cols = 2
    rows = (n_results + cols - 1) // cols
    
    fig, axes = plt.subplots(rows, cols, figsize=(15, 5 * rows))
    if rows == 1:
        axes = axes.reshape(1, -1)
    
    for idx, (combination, composite) in enumerate(results.items()):
        row = idx // cols
        col = idx % cols
        
        axes[row, col].imshow(composite)
        axes[row, col].set_title(f"Composite: {combination}", fontsize=12)
        axes[row, col].axis('off')
    
    # Hide empty subplots
    for idx in range(n_results, rows * cols):
        row = idx // cols
        col = idx % cols
        axes[row, col].axis('off')
    
    plt.tight_layout()
    plt.show()
    
    print("🎨 All composites displayed above!")
    print("📁 Check the 'outputs' folder for saved images.")

if __name__ == "__main__":
    main()

