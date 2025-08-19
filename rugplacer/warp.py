"""Rug warping utilities."""

from typing import Tuple, Optional
import numpy as np
import cv2


def warp_rug(rug_image, floor_mask, room_image) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
	"""Warp the rug image to match the floor perspective.

	Accepts PIL image for rug_image; floor_mask and room_image are numpy arrays.
	Returns (warped_rug, transform_matrix) or (None, None).
	"""
	try:
		rug_array = np.array(rug_image)
		floor_contours, _ = cv2.findContours(floor_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
		if not floor_contours:
			print("No floor contours found")
			return None, None
		floor_contour = max(floor_contours, key=cv2.contourArea)
		x, y, w, h = cv2.boundingRect(floor_contour)
		rug_w = int(w * 0.8)
		rug_h = int(h * 0.6)
		rug_resized = cv2.resize(rug_array, (rug_w, rug_h))
		src_points = np.float32([[0, 0], [rug_w, 0], [rug_w, rug_h], [0, rug_h]])
		perspective_offset = int(w * 0.1)
		dst_points = np.float32(
			[
				[x + perspective_offset, y + h - rug_h],
				[x + w - perspective_offset, y + h - rug_h],
				[x + w, y + h],
				[x, y + h],
			]
		)
		transform_matrix = cv2.getPerspectiveTransform(src_points, dst_points)
		warped_rug = cv2.warpPerspective(
			rug_resized, transform_matrix, (room_image.shape[1], room_image.shape[0])
		)
		print("Rug warped successfully")
		return warped_rug, transform_matrix
	except Exception as error:
		print(f"Error warping rug: {error}")
		return None, None


