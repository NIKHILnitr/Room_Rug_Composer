"""Model setup utilities (SAM)."""

from typing import Any


def download_sam_model():
	"""Download SAM model for floor segmentation if needed and return instance."""
	from segment_anything import sam_model_registry
	try:
		sam = sam_model_registry["vit_h"](checkpoint="sam_vit_h_4b8939.pth")
		print("SAM model loaded successfully!")
		return sam
	except Exception:
		print("Downloading SAM model...")
		import urllib.request
		url = "https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth"
		urllib.request.urlretrieve(url, "sam_vit_h_4b8939.pth")
		from segment_anything import sam_model_registry as _registry
		sam = _registry["vit_h"](checkpoint="sam_vit_h_4b8939.pth")
		print("SAM model downloaded and loaded!")
		return sam


def get_sam_predictor(sam: Any):
	"""Return a SAM predictor from a loaded SAM model."""
	from segment_anything import SamPredictor
	return SamPredictor(sam)


