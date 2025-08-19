"""High-level processing pipeline for rug placement."""

from typing import Dict
import os
import matplotlib.pyplot as plt

from .background import remove_background
from .floor import segment_floor
from .warp import warp_rug
from .blend import blend_images
from .io_utils import save_composite


def process_room_rug_combination(room_path: str, rug_path: str, predictor) -> "matplotlib.figure.Figure | None":
	"""Process a single room-rug combination and return the composite figure (or None)."""
	print(f"\nProcessing: {room_path} + {rug_path}")
	print("=" * 50)
	rug_no_bg = remove_background(rug_path)
	if rug_no_bg is None:
		return None
	floor_mask, room_image = segment_floor(room_path, predictor)
	if floor_mask is None:
		return None
	warped_rug, _ = warp_rug(rug_no_bg, floor_mask, room_image)
	if warped_rug is None:
		return None
	composite = blend_images(room_image, warped_rug, floor_mask)
	if composite is None:
		return None
	save_composite(composite, room_path, rug_path)
	fig = plt.figure(figsize=(10, 6))
	plt.imshow(composite)
	plt.title(f"Composite: {os.path.basename(room_path)} + {os.path.basename(rug_path)}")
	plt.axis('off')
	return fig


def process_all_combinations(room_images: list[str] | None = None, rug_images: list[str] | None = None, predictor=None) -> Dict[str, any]:
	"""Process all room-rug combinations and return dict of composites keyed by combination name."""
	if room_images is None:
		room_images = ["LivingRoom1.jpeg", "DiningRoom1.jpeg"]
	if rug_images is None:
		rug_images = ["rug1.jpg", "rug3.jpg"]
	results: Dict[str, any] = {}
	for room in room_images:
		for rug in rug_images:
			if os.path.exists(room) and os.path.exists(rug):
				fig = process_room_rug_combination(room, rug, predictor)
				if fig is not None:
					results[f"{room}_{rug}"] = fig
			else:
				print(f"Skipping {room} + {rug} - file not found")
	print(f"\nProcessed {len(results)} combinations successfully!")
	return results


