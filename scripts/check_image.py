"""Inspect a static raster without modifying it. Requires Pillow."""
import argparse
import json
import re
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("Install Pillow with python -m pip install Pillow")


def dimensions(value):
    if not re.fullmatch(r"[1-9][0-9]*[xX][1-9][0-9]*", value):
        raise argparse.ArgumentTypeError("Expected WIDTHxHEIGHT, e.g. 512x512")
    return tuple(map(int, value.lower().split("x")))


def inspect(args):
    with Image.open(args.path) as image:
        if getattr(image, "n_frames", 1) != 1:
            raise ValueError("Expected one static image")
        alpha = image.convert("RGBA").getchannel("A")
        low, high = alpha.getextrema()
        bounds = alpha.getbbox()
        errors = []
        if args.size and args.size != image.size:
            errors.append("size mismatch")
        if args.format and args.format.upper() != image.format:
            errors.append("format mismatch")
        if high == 0:
            errors.append("empty image")
        if args.transparent and low != 0:
            errors.append("no fully transparent pixels")
        if args.opaque and low != 255:
            errors.append("non-opaque pixels")
        return dict(format=image.format, size=image.size, alpha_range=[low, high],
                    visible_box=bounds, errors=errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    parser.add_argument("--size", type=dimensions, help="pixel dimensions, e.g. 512x512")
    parser.add_argument("--format", help="Pillow format name, e.g. PNG, JPEG or WEBP")
    background = parser.add_mutually_exclusive_group()
    background.add_argument("--transparent", action="store_true")
    background.add_argument("--opaque", action="store_true")
    args = parser.parse_args()
    try:
        report = inspect(args)
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))
    print(json.dumps(report))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    sys.exit(main())
