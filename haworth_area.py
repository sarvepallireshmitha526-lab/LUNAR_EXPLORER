
from PIL import Image

image = Image.open("haworth_terrain_crop.png")

width, height = image.size
total_pixels = width * height

# Possible resolutions in metres per pixel
resolutions = [1, 5, 20]

# One recorded boulder candidate, pending visual review
boulder_candidates = 1

print("LUNAR EXPLORER - HAWORTH AREA ANALYSIS")
print("--------------------------------------")
print("Image dimensions:", width, "x", height)
print("Total pixels:", total_pixels)

for resolution in resolutions:

    pixel_area = resolution ** 2

    area_m2 = total_pixels * pixel_area
    area_km2 = area_m2 / 1_000_000

    density = boulder_candidates / area_km2

    print("\nResolution:", resolution, "m/pixel")
    print("Estimated area:", round(area_km2, 6), "km2")
    print("Candidate density:",
          round(density, 4), "candidates/km2")

print("\nSTATUS: PROVISIONAL")
print("Image scale and candidate identification")
print("must be verified before scientific reporting.")
