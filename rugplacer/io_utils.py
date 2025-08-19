"""IO utilities for saving results."""

import os
from typing import Optional
import cv2
import numpy as np


def save_composite(composite_image: np.ndarray, room_name: str, rug_name: str, output_dir: str = "outputs") -> Optional[str]:
	"""Save the composite image and return the path."""
	try:
		os.makedirs(output_dir, exist_ok=True)
		room_base = os.path.splitext(room_name)[0]
		rug_base = os.path.splitext(rug_name)[0]
		output_filename = f"{room_base}_{rug_base}_composite.jpg"
		output_path = os.path.join(output_dir, output_filename)
		composite_bgr = cv2.cvtColor(composite_image, cv2.COLOR_RGB2BGR)
		cv2.imwrite(output_path, composite_bgr)
		print(f"Composite saved: {output_path}")
		return output_path
	except Exception as error:
		print(f"Error saving composite: {error}")
		return None


def save_demo_result(composite_image: np.ndarray, room_name: str, rug_name: str, output_dir: str = "outputs") -> Optional[str]:
	"""Save the demo composite image and return the path."""
	try:
		os.makedirs(output_dir, exist_ok=True)
		room_base = os.path.splitext(room_name)[0]
		rug_base = os.path.splitext(rug_name)[0]
		output_path = os.path.join(output_dir, f"{room_base}_{rug_base}_demo.jpg")
		composite_bgr = cv2.cvtColor(composite_image, cv2.COLOR_RGB2BGR)
		cv2.imwrite(output_path, composite_bgr)
		print(f"✅ Result saved to: {output_path}")
		return output_path
	except Exception as error:
		print(f"❌ Error saving result: {error}")
		return None


