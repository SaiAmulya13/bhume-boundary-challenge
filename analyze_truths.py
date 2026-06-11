from bhume import load
from bhume.baseline import _utm_for

village = load("data/34855_vadnerbhairav_chandavad_nashik")

utm = _utm_for(village.example_truths.geometry.iloc[0])

official = village.plots.to_crs(utm)
truth = village.example_truths.to_crs(utm)

for pn in village.example_truths.index:

    o = official.loc[pn, "geometry"].centroid
    t = truth.loc[pn, "geometry"].centroid

    dx = t.x - o.x
    dy = t.y - o.y

    print(
        pn,
        "dx=", round(dx, 2),
        "dy=", round(dy, 2)
    )