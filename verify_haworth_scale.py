
from PIL import Image
import os

files = [
    "haworth.png",
    "haworth_terrain_crop.png"
]

for filename in files:

    if not os.path.exists(filename):
        print(f"\nMissing file: {filename}")
        continue

    image = Image.open(filename)

    print("\nIMAGE:", filename)
    print("Dimensions:", image.size)
    print("Format:", image.format)
    print("Mode:", image.mode)

    width, height = image.size
    print("Total pixels:", width * height)

print("\nREFERENCE INFORMATION")
print("Original LROC mosaic scale: 1 metre per pixel")
print("PNG scale: NOT YET VERIFIED")
