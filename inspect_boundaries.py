from bhume import load
import rasterio

village = load("data/34855_vadnerbhairav_chandavad_nashik")

with rasterio.open(village.boundaries_path) as src:
    print("Shape:", src.shape)
    print("Bands:", src.count)
    print("CRS:", src.crs)
    print("Bounds:", src.bounds)

    arr = src.read(1)

    print("Min:", arr.min())
    print("Max:", arr.max())
    print("Unique sample:", sorted(set(arr.flatten()))[:20])