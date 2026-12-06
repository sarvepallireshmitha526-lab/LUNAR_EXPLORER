
import rasterio
import numpy as np

file_path = "data/raw_data/LDSM_80S_80MPP_ADJ.TIF"

with rasterio.open(file_path) as dataset:

    slope = dataset.read(1, masked=True)

    print("\n===== LUNAR SLOPE STATISTICS =====")

    print("Valid pixels:", slope.count())
    print("Minimum slope:", slope.min(), "degrees")
    print("Maximum slope:", slope.max(), "degrees")
    print("Mean slope:", slope.mean(), "degrees")
    print("Median slope:", np.ma.median(slope), "degrees")

    print("\n===== DATA VALIDATION =====")

    print("Raster dimensions:", dataset.width, "x", dataset.height)
    print("Pixel resolution:", dataset.res)
    print("CRS:", dataset.crs)

    print("\nSlope data inspection completed!")
