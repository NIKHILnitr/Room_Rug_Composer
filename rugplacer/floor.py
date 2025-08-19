"""Floor detection utilities."""

from typing import Tuple, Optional
import numpy as np
import cv2


def detect_floor_simple(room_path: str) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
	"""Improved floor detection using edge detection and simple heuristics.

	Returns (floor_mask, room_image_rgb) or (None, None) on failure.
	"""
	try:
		room = cv2.imread(room_path)
		room_rgb = cv2.cvtColor(room, cv2.COLOR_BGR2RGB)
		h, w = room_rgb.shape[:2]
		gray = cv2.cvtColor(room, cv2.COLOR_BGR2GRAY)
		floor_mask = np.zeros((h, w), dtype=np.uint8)
		floor_start = int(h * 0.65)
		floor_mask[floor_start:, :] = 255
		edges = cv2.Canny(gray, 50, 150)
		lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=100, minLineLength=w // 4, maxLineGap=20)
		if lines is not None:
			for line in lines:
				x1, y1, x2, y2 = line[0]
				if abs(y1 - y2) < 20 and y1 > h * 0.5:
					floor_mask[y1:, :] = 255
		kernel = np.ones((5, 5), np.uint8)
		floor_mask = cv2.morphologyEx(floor_mask, cv2.MORPH_CLOSE, kernel)
		floor_mask = cv2.medianBlur(floor_mask, 5)
		return floor_mask, room_rgb
	except Exception as error:
		print(f"Error detecting floor in {room_path}: {error}")
		return None, None


def segment_floor(room_image_path: str, predictor) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
	"""Placeholder SAM-based floor segmentation wrapper.

	For compatibility with prior API, returns a simple heuristic mask.
	"""
	return detect_floor_simple(room_image_path)


