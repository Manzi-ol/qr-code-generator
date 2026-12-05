# QR Code Generator

> Project #24 - [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol)

A small Python CLI that turns any text or URL into a QR code. Outputs PNG or SVG,
supports custom colors, quiet-zone size and all four error-correction levels.

## Install

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Use it

```bash
python qrcode_gen.py "https://github.com/Manzi-ol" -o manzi.png
python qrcode_gen.py "WIFI:T:WPA;S:MyNetwork;P:secret;;" -o wifi.png --size 8
python qrcode_gen.py "https://example.com" -o site.svg --fill "#4f46e5"
```

Options:

| Flag | Default | Meaning |
|------|---------|---------|
| `-o, --output` | `qr.png` | Output file; `.png` or `.svg` |
| `--size` | `10` | Pixel size of each module |
| `--border` | `4` | Quiet zone in modules |
| `--error` | `M` | Error correction: `L`, `M`, `Q`, `H` |
| `--fill` | `black` | Foreground color |
| `--back` | `white` | Background color |

Higher error correction survives more damage but makes the code denser.

## Test

```bash
python -m unittest -v
```

## How it works

`qrcode.QRCode` does the encoding and masking. The CLI validates input, asks the
library to fit the smallest version that holds the data, then saves the image:

```python
qr = qrcode.QRCode(error_correction=ERROR_LEVELS[error], box_size=box_size, border=border)
qr.add_data(data)
qr.make(fit=True)
qr.make_image(fill_color=fill, back_color=back).save(output)
```

---

Built by [Manzi](https://github.com/Manzi-ol) - Phase 2: Real Projects.