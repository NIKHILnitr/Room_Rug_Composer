"""
Rug Placer package

Provides a structured, modular implementation of the rug placement system.
"""

from .background import remove_background, remove_background_conservative_color
from .floor import detect_floor_simple, segment_floor
from .warp import warp_rug
from .blend import blend_images
from .io_utils import save_composite, save_demo_result
from .models import download_sam_model, get_sam_predictor
from .pipeline import process_room_rug_combination, process_all_combinations

__all__ = [
	"remove_background",
	"remove_background_conservative_color",
	"detect_floor_simple",
	"segment_floor",
	"warp_rug",
	"blend_images",
	"save_composite",
	"save_demo_result",
	"download_sam_model",
	"get_sam_predictor",
	"process_room_rug_combination",
	"process_all_combinations",
]


