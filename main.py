
# LUNAR EXPLORER
# Phase 6.4.2 - Haworth Image Analysis

from PIL import Image
import os

print("=" * 55)
print("       LUNAR EXPLORER - HAWORTH ANALYSIS")
print("=" * 55)

# STEP 1: Image filename
image_name = "haworth.png"

# STEP 2: Check whether image exists
if not os.path.exists(image_name):

    print("\nERROR: Haworth image not found!")
    print("Place haworth.png inside the LUNAR_EXPLORER folder.")

else:

    # STEP 3: Open lunar image
    image = Image.open(image_name)

    width_pixels, height_pixels = image.size

    print("\nIMAGE INFORMATION")
    print("-" * 55)

    print("Image width:", width_pixels, "pixels")
    print("Image height:", height_pixels, "pixels")
    print("Image format:", image.format)

    # STEP 4: Image resolution
    resolution = 1.0  # Example: metres per pixel

    # STEP 5: Calculate mapped area
    width_m = width_pixels * resolution
    height_m = height_pixels * resolution

    area_km2 = (width_m * height_m) / 1000000

    print("\nAREA CALCULATION")
    print("-" * 55)

    print("Resolution:", resolution, "metres/pixel")
    print("Mapped area:", round(area_km2, 6), "km²")

    # STEP 6: Enter manually identified boulders
    boulder_count = int(input("\nEnter identified boulder count: "))

    # STEP 7: Calculate density
    if area_km2 > 0:

        density = boulder_count / area_km2

        print("\nBOULDER ANALYSIS")
        print("-" * 55)

        print("Boulder count:", boulder_count)
        print("Mapped area:", round(area_km2, 6), "km²")
        print("Boulder density:", round(density, 2),
              "boulders/km²")

    else:
        print("Invalid mapped area.")

    # STEP 8: Display image
    image.show()

print("\nANALYSIS COMPLETED")
print("=" * 55)

# LUNAR EXPLORER
# Phase 6.4.3 - Boulder Research Dataset

boulder_data = {
    "Haworth": {
        "image_width": 751,
        "image_height": 548,
        "resolution_m_per_pixel": 1.0,
        "boulder_count": 85,
        "area_km2": 0.411548,
        "density": 206.54,
        "status": "Preliminary - needs verification"
    }
}

print("=" * 55)
print("       LUNAR EXPLORER - BOULDER RESEARCH")
print("=" * 55)

for site, data in boulder_data.items():

    print("\nSite:", site)
    print("Image width:", data["image_width"], "pixels")
    print("Image height:", data["image_height"], "pixels")
    print("Boulder count:", data["boulder_count"])
    print("Mapped area:", data["area_km2"], "km2")
    print("Boulder density:", data["density"], "boulders/km2")
    print("Research status:", data["status"])

# LUNAR EXPLORER
# Mission 1 - Boulder Identification Methodology

print("=" * 55)
print("LUNAR BOULDER IDENTIFICATION")
print("=" * 55)

features = {
    "Distinct shape": True,
    "Visible shadow": True,
    "Surface contrast": True,
    "Separate object boundary": True
}

print("\nIDENTIFICATION CHECKLIST")

for feature, observed in features.items():

    print(feature, ":", observed)

if all(features.values()):

    print("\nResult: All visual clues are present.")
    print("Status: Candidate boulder for manual review.")

else:

    print("\nResult: Some visual clues are missing.")
    print("Status: Requires further inspection.")
from PIL import Image

image = Image.open("haworth.png").convert("RGBA")
alpha = image.getchannel("A")

total_pixels = image.width * image.height
non_transparent_pixels = sum(
    1 for value in alpha.getdata() if value > 0
)

print("\nPIXEL AREA ANALYSIS")
print("------------------------------")
print("Total image pixels:", total_pixels)
print("Non-transparent pixels:", non_transparent_pixels)
print("Transparent pixels:", total_pixels - non_transparent_pixels)
print("Terrain bounding box:", alpha.getbbox())
from PIL import Image

image = Image.open("haworth.png").convert("RGBA")

terrain = image.crop((215, 113, 536, 434))

terrain.save("haworth_terrain_crop.png")

print("\nTERRAIN CROP CREATED")
print("Crop dimensions:", terrain.size)
print("Saved as: haworth_terrain_crop.png")

# LUNAR EXPLORER
# Mission 1 - Haworth Feature Classification

print("=" * 55)
print("HAWORTH TERRAIN FEATURE CLASSIFICATION")
print("=" * 55)

features = {
    "Left region": "Possible impact craters",
    "Upper region": "Uncertain shadow pockets",
    "Central region": "Overlapping depressions and ridges",
    "Lower-right region": "Rounded ridge and dark pits",
    "Right edge": "Possible imaging artefact"
}

for region, observation in features.items():
    print(f"{region}: {observation}")

print("\nResearch status: Preliminary visual observations")
print("Boulder count: Not yet verified")

# MISSION 1 - MANUAL FEATURE CLASSIFICATION

print("\n" + "=" * 55)
print("HAWORTH MANUAL FEATURE CLASSIFICATION")
print("=" * 55)

features = {
    "Feature_01": "UNCERTAIN",
    "Feature_02": "CRATER",
    "Feature_03": "SHADOW",
    "Feature_04": "BOULDER_CANDIDATE"
}

for feature, classification in features.items():
    print(feature, ":", classification)

print("\nTotal features recorded:", len(features))
print("Note: Example records only, not actual image observations.")

# MISSION 1.2 - PIXEL COORDINATE MAPPING

from PIL import Image

image = Image.open("haworth_terrain_crop.png")

print("\n" + "=" * 55)
print("HAWORTH PIXEL COORDINATE SYSTEM")
print("=" * 55)

print("Image width:", image.width)
print("Image height:", image.height)

# Example coordinate for practice only
x = 120
y = 85

print("\nExample feature location")
print("X coordinate:", x)
print("Y coordinate:", y)

if 0 <= x < image.width and 0 <= y < image.height:
    print("Coordinate status: Valid")
else:
    print("Coordinate status: Outside image")

# LUNAR EXPLORER
# Mission 1.3 - Interactive Pixel Coordinate Mapping

import tkinter as tk
from PIL import Image, ImageTk

image = Image.open("haworth_terrain_crop.png").convert("RGB")

original_width, original_height = image.size

# Display image at twice its original size
scale = 2

display_image = image.resize(
    (original_width * scale, original_height * scale)
)

root = tk.Tk()
root.title("LUNAR EXPLORER - Haworth Coordinate Mapper")

photo = ImageTk.PhotoImage(display_image)

canvas = tk.Canvas(
    root,
    width=display_image.width,
    height=display_image.height
)

canvas.pack()

canvas.create_image(0, 0, anchor="nw", image=photo)

print("\nHAWORTH COORDINATE MAPPER")
print("Click on a feature in the image.")
print("Press the close button when finished.")

def get_coordinates(event):
    x = event.x // scale
    y = event.y // scale

    if 0 <= x < original_width and 0 <= y < original_height:
        print("Selected pixel: X =", x, "| Y =", y)

        canvas.create_oval(
            event.x - 4,
            event.y - 4,
            event.x + 4,
            event.y + 4,
            fill="red",
            outline="white"
        )

canvas.bind("<Button-1>", get_coordinates)

root.mainloop()

# LUNAR EXPLORER
# Mission 1.4 - Feature Identification and Mapping

import tkinter as tk
from tkinter import simpledialog
from PIL import Image, ImageTk

image = Image.open("haworth_terrain_crop.png").convert("RGB")

original_width, original_height = image.size
scale = 2

display_image = image.resize(
    (original_width * scale, original_height * scale)
)

root = tk.Tk()
root.title("Haworth - Feature Identification")

photo = ImageTk.PhotoImage(display_image)

canvas = tk.Canvas(
    root,
    width=display_image.width,
    height=display_image.height
)

canvas.pack()
canvas.create_image(0, 0, anchor="nw", image=photo)

features = []

categories = [
    "BOULDER_CANDIDATE",
    "CRATER",
    "SHADOW",
    "UNCERTAIN"
]

def record_feature(event):
    x = event.x // scale
    y = event.y // scale

    if not (0 <= x < original_width and 0 <= y < original_height):
        return

    category = simpledialog.askstring(
        "Feature Classification",
        "Enter classification:\n"
        "1. BOULDER_CANDIDATE\n"
        "2. CRATER\n"
        "3. SHADOW\n"
        "4. UNCERTAIN",
        parent=root
    )

    if category is None:
        return

    category = category.strip().upper()

    if category not in categories:
        print("Invalid classification. Feature not recorded.")
        return

    feature_id = len(features) + 1

    features.append({
        "id": feature_id,
        "x": x,
        "y": y,
        "classification": category
    })

    canvas.create_oval(
        event.x - 5,
        event.y - 5,
        event.x + 5,
        event.y + 5,
        outline="red",
        width=2
    )

    print(
        f"Feature {feature_id}: "
        f"X={x}, Y={y}, Classification={category}"
    )

canvas.bind("<Button-1>", record_feature)

print("\nHAWORTH FEATURE MAPPING STARTED")
print("Click a feature and enter its classification.")
print("Close the image window when finished.")

root.mainloop()

print("\n" + "=" * 55)
print("HAWORTH FEATURE INVENTORY")
print("=" * 55)

for feature in features:
    print(feature)

boulder_candidates = sum(
    1 for feature in features
    if feature["classification"] == "BOULDER_CANDIDATE"
)

print("\nTotal recorded features:", len(features))
print("Boulder candidates:", boulder_candidates)
print("Research status: Requires visual verification")
