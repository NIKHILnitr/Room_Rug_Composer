"""Command-line interface for the rug placer package."""

import argparse
import os

from .models import download_sam_model, get_sam_predictor
from .pipeline import process_room_rug_combination, process_all_combinations


def build_parser() -> argparse.ArgumentParser:
	parser = argparse.ArgumentParser(description="AI-Powered Rug Placement")
	parser.add_argument("--room", type=str, help="Path to room image")
	parser.add_argument("--rug", type=str, help="Path to rug image")
	parser.add_argument("--batch", action="store_true", help="Process all available combinations")
	parser.add_argument("--no-gui", action="store_true", help="Disable matplotlib display")
	return parser


def main(argv: list[str] | None = None) -> int:
	parser = build_parser()
	args = parser.parse_args(argv)
	print("Initializing SAM model...")
	sam = download_sam_model()
	predictor = get_sam_predictor(sam)
	if args.room and args.rug:
		if os.path.exists(args.room) and os.path.exists(args.rug):
			fig = process_room_rug_combination(args.room, args.rug, predictor)
			if fig is None:
				print("Failed to process.")
				return 1
			if not args.no_gui:
				import matplotlib.pyplot as plt
				plt.show()
			return 0
		else:
			print("Error: One or both image files not found")
			return 2
	if args.batch:
		results = process_all_combinations(predictor=predictor)
		if not args.no_gui and results:
			import matplotlib.pyplot as plt
			for key, fig in results.items():
				plt.figure(fig.number)
			plt.show()
		return 0
	parser.print_help()
	return 0


if __name__ == "__main__":
	raise SystemExit(main())


