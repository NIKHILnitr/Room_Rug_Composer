"""Background removal utilities."""

from typing import Optional
from PIL import Image
import numpy as np
import cv2


def remove_background(image_path: str) -> Optional[Image.Image]:
	"""Remove background from rug image using rembg with improved parameters.

	Returns a PIL image with alpha channel or None on failure.
	"""
	try:
		input_image = Image.open(image_path)
		try:
			from rembg import remove, new_session
			session = new_session()
			output_image = remove(
				input_image,
				session=session,
				alpha_matting=True,
				alpha_matting_foreground_threshold=240,
				alpha_matting_background_threshold=10,
				alpha_matting_erode_size=10,
			)
			print(f"✅ Background removed with alpha matting from {image_path}")
		except Exception:
			from rembg import remove
			output_image = remove(input_image)
			print(f"✅ Background removed with basic method from {image_path}")
		return output_image
	except Exception as error:
		print(f"Error removing background from {image_path}: {error}")
		return None


def remove_background_conservative_color(image_path: str) -> Optional[Image.Image]:
	"""Very conservative color-based background removal that preserves rug details."""
	try:
		img = cv2.imread(image_path)
		img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
		hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
		lower_light = np.array([0, 0, 238])
		upper_light = np.array([180, 10, 255])
		light_mask = cv2.inRange(hsv, lower_light, upper_light)
		rug_mask = cv2.bitwise_not(light_mask)
		kernel = np.ones((3, 3), np.uint8)
		rug_mask = cv2.morphologyEx(rug_mask, cv2.MORPH_CLOSE, kernel)
		_, alpha = cv2.threshold(rug_mask, 230, 255, cv2.THRESH_BINARY)
		alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
		rgba = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2RGBA)
		transparent = alpha < 5
		rgba[transparent, 0] = 0
		rgba[transparent, 1] = 0
		rgba[transparent, 2] = 0
		rgba[:, :, 3] = alpha
		pil_image = Image.fromarray(rgba)
		print(f"✅ Background removed with conservative color masking from {image_path}")
		return pil_image
	except Exception as error:
		print(f"Error in conservative color background removal from {image_path}: {error}")
		return None


