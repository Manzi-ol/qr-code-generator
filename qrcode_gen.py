#!/usr/bin/env python3
"""Generate QR codes from text or URLs.

Project #24 - Manzi's 100 GitHub Projects Roadmap
"""
from __future__ import annotations

import argparse
from pathlib import Path

import qrcode
from qrcode.constants import (
    ERROR_CORRECT_H,
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
)

ERROR_LEVELS = {
    "L": ERROR_CORRECT_L,
    "M": ERROR_CORRECT_M,
    "Q": ERROR_CORRECT_Q,
    "H": ERROR_CORRECT_H,
}


def generate_qr(
    data: str,
    output: str | Path,
    box_size: int = 10,
    border: int = 4,
    error: str = "M",
    fill: str = "black",
    back: str = "white",
) -> Path:
    """Encode ``data`` into a QR image saved at ``output`` and return the path."""
    data = data.strip()
    if not data:
        raise ValueError("Data to encode cannot be empty")
    if box_size < 1:
        raise ValueError("box_size must be at least 1")
    if border < 0:
        raise ValueError("border cannot be negative")

    error = error.upper()
    if error not in ERROR_LEVELS:
        raise ValueError("error must be one of " + ", ".join(ERROR_LEVELS))

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_LEVELS[error],
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    image = qr.make_image(fill_color=fill, back_color=back)

    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output)
    return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a QR code image from text or a URL."
    )
    parser.add_argument("data", help="Text or URL to encode")
    parser.add_argument(
        "-o",
        "--output",
        default="qr.png",
        help="Output file (.png or .svg). Default: qr.png",
    )
    parser.add_argument(
        "--size", type=int, default=10, help="Module size in pixels (default: 10)"
    )
    parser.add_argument(
        "--border", type=int, default=4, help="Quiet zone in modules (default: 4)"
    )
    parser.add_argument(
        "--error",
        default="M",
        choices=sorted(ERROR_LEVELS),
        help="Error-correction level (default: M)",
    )
    parser.add_argument("--fill", default="black", help="Foreground color")
    parser.add_argument("--back", default="white", help="Background color")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    path = generate_qr(
        args.data,
        args.output,
        box_size=args.size,
        border=args.border,
        error=args.error,
        fill=args.fill,
        back=args.back,
    )
    print(f"Saved {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())