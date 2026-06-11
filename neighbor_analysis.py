from bhume import load
from bhume.baseline import _utm_for

village = load("data/34855_vadnerbhairav_chandavad_nashik")

utm = _utm_for(village.example_truths.geometry.iloc[0])

official = village.plots.to_crs(utm)
truth = village.example_truths.to_crs(utm)

for pn in village.example_truths.index:

    o = official.loc[pn, "geometry"].centroid
    t = truth.loc[pn, "geometry"].centroid

    print(
        pn,
        round(o.x, 1),
        round(o.y, 1),
        round(t.x - o.x, 2),
        round(t.y - o.y, 2)
    )