from pathlib import Path
from PIL import Image, ImageDraw

folder = Path(__file__).resolve().parent / "assets" / "icons"
folder.mkdir(parents=True, exist_ok=True)

image = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)

# Background
draw.rounded_rectangle(
    (10, 10, 502, 502),
    radius=110,
    fill="#0f172a"
)

# Shield
draw.polygon(
    [
        (256, 55),
        (420, 120),
        (400, 310),
        (350, 390),
        (256, 455),
        (162, 390),
        (112, 310),
        (92, 120)
    ],
    fill="#2563eb"
)

# Lock handle
draw.rounded_rectangle(
    (190, 140, 322, 290),
    radius=60,
    outline="#ffffff",
    width=22
)

# Lock body
draw.rounded_rectangle(
    (160, 235, 352, 365),
    radius=25,
    fill="#ffffff"
)

# Keyhole
draw.ellipse(
    (235, 265, 277, 307),
    fill="#0f172a"
)

draw.rounded_rectangle(
    (246, 290, 266, 335),
    radius=8,
    fill="#0f172a"
)

# Save PNG
image.save(folder / "securepass.png")

# Save Windows ICO
image.save(
    folder / "securepass.ico",
    sizes=[
        (16, 16),
        (32, 32),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256)
    ]
)

print("SecurePass Pro icons created successfully!")