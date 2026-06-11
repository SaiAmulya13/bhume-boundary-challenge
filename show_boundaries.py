import rasterio
from PIL import Image
from bhume import load

village = load("data/34855_vadnerbhairav_chandavad_nashik")

with rasterio.open(village.boundaries_path) as src:
    arr = src.read(1)

Image.fromarray(arr).save("boundaries_preview.png")

print("Saved boundaries_preview.png")