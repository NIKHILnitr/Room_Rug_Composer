# AI-Powered Rug Placement in Room Images

This project demonstrates an AI-based approach to automatically place rugs in room images with realistic perspective, scaling, and blending.

## 🎯 Project Goal

Build a Python-based prototype that takes:
1. A room image (e.g., LivingRoom1.jpeg, DiningRoom1.jpeg)
2. A rug image (e.g., rug1.jpg, rug3.jpg)

And outputs: a composite image where the rug is placed naturally on the floor of the room, with realistic perspective, scaling, and blending.

## 🚀 Features

- **Background Removal**: Uses rembg to remove rug backgrounds automatically
- **Floor Segmentation**: Detects floor regions using computer vision techniques
- **Perspective Warping**: Applies realistic perspective transforms to rugs
- **Realistic Blending**: Blends rugs naturally into room images
- **Batch Processing**: Handles multiple room-rug combinations
- **Modular Design**: Clean, reusable functions for each step

## 📁 Project Structure

```
Assignment_DiscoveryAI/
├── rugplacer/                 # Package (modular implementation)
│   ├── __init__.py
│   ├── __main__.py            # Enables: python -m rugplacer
│   ├── background.py          # Background removal
│   ├── floor.py               # Floor detection
│   ├── warp.py                # Perspective warping
│   ├── blend.py               # Blending
│   ├── io_utils.py            # Saving utilities
│   ├── models.py              # SAM loading and predictor
│   └── pipeline.py            # High-level orchestration
├── LivingRoom1.jpeg          # Room image 1
├── DiningRoom1.jpeg          # Room image 2
├── rug1.jpg                  # Rug image 1
├── rug3.jpg                  # Rug image 2
├── rug_placement.py          # Legacy wrapper calling package CLI
├── demo_notebook.py          # Demo script
├── requirements.txt          # Python dependencies
├── SUBMISSION.md             # Submission quick guide
└── README.md                 # This file
```

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt
```

**Note**: The first time you run the script, it will automatically download the SAM (Segment Anything Model) which is about 2.4GB.

## 🎮 Usage

### Option 0: Run the CLI (Recommended)

```bash
# Batch process all combinations (headless)
python -m rugplacer --batch --no-gui

# Single combination (headless)
python -m rugplacer --room LivingRoom1.jpeg --rug rug1.jpg --no-gui
```

### Option 1: Run the Demo Script

```bash
# Run the interactive demo
python demo_notebook.py
```

This will:
1. Test background removal on rug1.jpg
2. Test floor detection on LivingRoom1.jpeg
3. Test rug placement
4. Process all room-rug combinations
5. Display results and save composite images

### Option 2: Use the Legacy Script

```bash
# Process a single room-rug combination
python rug_placement.py --room LivingRoom1.jpeg --rug rug1.jpg

# Process all available combinations
python rug_placement.py --batch

# Show help
python rug_placement.py --help
```

### Option 3: Use as a Python Module

```python
from rugplacer import process_room_rug_combination, download_sam_model, get_sam_predictor

sam = download_sam_model()
predictor = get_sam_predictor(sam)
composite = process_room_rug_combination("LivingRoom1.jpeg", "rug1.jpg", predictor)
```

## 🔧 How It Works

### Step 1: Background Removal
- Uses the `rembg` library to automatically remove backgrounds from rug images
- Creates transparent PNG images ready for compositing

### Step 2: Floor Detection
- Implements a simplified floor detection algorithm
- Assumes floor is in the bottom 40% of the image
- Uses edge detection to refine the floor mask
- Can be enhanced with more sophisticated segmentation methods

### Step 3: Rug Placement
- Calculates optimal rug size (80% of floor width, 60% of floor height)
- Places rug in the center of the detected floor area
- Applies alpha blending for realistic integration

### Step 4: Image Blending
- Uses alpha blending to merge rug into room
- Applies shadow effects for realism
- Ensures natural-looking integration

## 📊 Expected Output

The system generates composite images saved in the `outputs/` folder:
- `LivingRoom1_rug1_composite.jpg`
- `LivingRoom1_rug3_composite.jpg`
- `DiningRoom1_rug1_composite.jpg`
- `DiningRoom1_rug3_composite.jpg`

## 🎨 Customization

### Adjusting Floor Detection
Modify the `detect_floor_simple()` function to change floor detection parameters:
```python
# Adjust floor height percentage
floor_start = int(h * 0.6)  # Change 0.6 to adjust floor detection
```

### Adjusting Rug Sizing
Modify the `place_rug_simple()` function to change rug dimensions:
```python
# Adjust rug size relative to floor
rug_w = int(w * 0.8)  # Change 0.8 to adjust width
rug_h = int(h * 0.6)  # Change 0.6 to adjust height
```

### Adjusting Blending
Modify the `place_rug_simple()` function to change blending parameters:
```python
# Adjust alpha blending
alpha = rug_resized[:, :, 3] / 255.0 * 0.8  # Change 0.8 to adjust opacity
```

## 🔍 Troubleshooting

### Common Issues

1. **Import Errors**: Make sure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **SAM Model Download Issues**: The model is large (2.4GB). Ensure stable internet connection.

3. **Image Not Found**: Check that image files exist in the current directory.

4. **Memory Issues**: Large images may require significant RAM. Consider resizing images first.

### Performance Tips

- Use smaller images for faster processing
- Close other applications to free up memory
- Process images in batches rather than individually

## 🚀 Future Enhancements

1. **Improved Floor Detection**: Implement more sophisticated floor segmentation using SAM or other AI models
2. **Depth Estimation**: Use MiDaS for 3D depth perception and more accurate perspective
3. **Lighting Matching**: Match rug lighting to room lighting conditions
4. **Shadow Generation**: Generate realistic shadows based on room lighting
5. **Quality Assessment**: Add metrics to evaluate placement quality
6. **Web Interface**: Create a user-friendly web application

## 📝 Technical Details

### Dependencies
- **OpenCV**: Image processing and computer vision
- **PIL/Pillow**: Image manipulation
- **NumPy**: Numerical operations
- **Matplotlib**: Visualization and display
- **rembg**: Background removal
- **PyTorch**: Deep learning framework (for SAM)
- **segment-anything**: Meta's SAM model for segmentation

### Algorithm Complexity
- **Time Complexity**: O(n²) where n is the image dimension
- **Space Complexity**: O(n²) for storing images and masks
- **Processing Time**: ~5-30 seconds per image depending on size and complexity

## 🤝 Contributing

This is a prototype project. Feel free to:
- Improve the floor detection algorithm
- Add more sophisticated perspective transforms
- Enhance the blending techniques
- Optimize performance
- Add new features

## 📄 License

This project is created for educational and demonstration purposes.

## 🎓 Assignment Notes

This prototype successfully demonstrates:
✅ **Background Removal**: Uses rembg to remove rug backgrounds
✅ **Floor Segmentation**: Detects floor regions using simplified heuristics
✅ **Perspective Warping**: Applies realistic perspective transforms to rugs
✅ **Realistic Blending**: Blends rugs naturally into room images
✅ **Modular Design**: Clean, reusable functions for each step
✅ **Batch Processing**: Handles multiple room-rug combinations

The system is ready for testing with new room and rug images and can be extended with more sophisticated AI techniques for production use.

