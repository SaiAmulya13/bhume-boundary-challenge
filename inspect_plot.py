from bhume import load, patch_for_plot
from bhume.geo import open_imagery
from PIL import Image

village = load("data/34855_vadnerbhairav_chandavad_nashik")

pn = village.plots.index[0]

with open_imagery(village.imagery_path) as src:
    patch = patch_for_plot(src, village.plot(pn), pad_m=30)

Image.fromarray(patch.image).save("plot1.png")

print("Saved plot1.png")