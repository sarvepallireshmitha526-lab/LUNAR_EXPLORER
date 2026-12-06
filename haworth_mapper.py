
# LUNAR EXPLORER
# Mission 1.4 - Haworth Feature Mapping
# Saves observations into a CSV file

import tkinter as tk
from tkinter import simpledialog, messagebox
from PIL import Image, ImageTk
import csv

# Load the cropped lunar image
image = Image.open("haworth_terrain_crop.png").convert("RGB")

original_width, original_height = image.size
scale = 2

display_image = image.resize(
    (original_width * scale, original_height * scale)
)

# Create application window
root = tk.Tk()
root.title("LUNAR EXPLORER - Haworth Feature Mapper")

photo = ImageTk.PhotoImage(display_image)

canvas = tk.Canvas(
    root,
    width=display_image.width,
    height=display_image.height
)

canvas.pack()

canvas.create_image(0, 0, anchor="nw", image=photo)

# Store observations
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
        "Enter one category:\n"
        "BOULDER_CANDIDATE\n"
        "CRATER\n"
        "SHADOW\n"
        "UNCERTAIN",
        parent=root
    )

    if category is None:
        return

    category = category.strip().upper()

    if category not in categories:
        messagebox.showwarning(
            "Invalid category",
            "Please enter one of the four listed categories."
        )
        return

    feature_id = len(features) + 1

    features.append({
        "feature_id": feature_id,
        "x_pixel": x,
        "y_pixel": y,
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
        f"X={x}, Y={y}, Category={category}"
    )


def save_features():

    filename = "haworth_features.csv"

    with open(filename, "w", newline="", encoding="utf-8") as file:

        fieldnames = [
            "feature_id",
            "x_pixel",
            "y_pixel",
            "classification"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(features)

    print("\nFEATURE DATA SAVED")
    print("File:", filename)
    print("Total observations:", len(features))

    root.destroy()


canvas.bind("<Button-1>", record_feature)

root.protocol("WM_DELETE_WINDOW", save_features)

print("HAWORTH FEATURE MAPPER")
print("Click visible features and classify them.")
print("Close the window to save your observations.")

root.mainloop()

import csv

features = [
    [1, 164, 146, "CRATER"],
    [2, 161, 179, "UNCERTAIN"],
    [3, 162, 146, "BOULDER_CANDIDATE"],
    [4, 152, 146, "CRATER"]
]

filename = "haworth_features_consolidated.csv"

with open(filename, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "feature_id",
        "x_pixel",
        "y_pixel",
        "classification"
    ])

    writer.writerows(features)

# Calculate classification totals
counts = {}

for feature in features:
    category = feature[3]
    counts[category] = counts.get(category, 0) + 1

print("HAWORTH FEATURE INVENTORY")
print("-------------------------")

for category, count in counts.items():
    print(f"{category}: {count}")

print("\nTotal observations:", len(features))
print("Saved file:", filename)

print("\nREVIEW REQUIRED")
print("Feature 1 and Feature 3 are very close together.")
print("Check whether they represent the same physical feature.")
