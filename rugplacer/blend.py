"""Image blending utilities."""

from typing import Optional
import numpy as np


def blend_images(room_image, warped_rug, floor_mask) -> Optional[np.ndarray]:
	"""Blend the warped rug realistically into the room image.

	Returns composite image array or None on failure.
	"""
	try:
		composite = room_image.copy()
		rug_alpha = warped_rug[:, :, 3] if warped_rug.shape[2] == 4 else np.ones(warped_rug.shape[:2])
		floor_region = floor_mask > 0
		for channel_index in range(3):
			rug_channel = warped_rug[:, :, channel_index] if warped_rug.shape[2] >= 3 else warped_rug[:, :, 0]
			room_channel = room_image[:, :, channel_index]
			alpha = rug_alpha * 0.8
			composite[:, :, channel_index] = np.where(
				floor_region,
				rug_channel * alpha + room_channel * (1 - alpha),
				room_channel,
			)
		shadow = np.zeros_like(floor_mask, dtype=np.float32)
		shadow[floor_region] = 0.3
		for channel_index in range(3):
			composite[:, :, channel_index] = np.where(
				floor_region,
				composite[:, :, channel_index] * (1 - shadow),
				composite[:, :, channel_index],
			)
		print("Images blended successfully")
		return composite
	except Exception as error:
		print(f"Error blending images: {error}")
		return None


