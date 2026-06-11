from pathlib import Path
import statistics

import geopandas as gpd
from shapely.affinity import translate

from bhume import load, score, write_predictions


def utm_for(geom):
    lon = geom.centroid.x
    return f"EPSG:{32600 + int((lon + 180) // 6) + 1}"


def smart_shift(village):

    utm = utm_for(village.example_truths.geometry.iloc[0])

    official_u = village.plots.to_crs(utm)
    truth_u = village.example_truths.to_crs(utm)

    dxs = []
    dys = []

    for pn in village.example_truths.index:
        if pn in official_u.index:
            o = official_u.loc[pn, "geometry"].centroid
            t = truth_u.loc[pn, "geometry"].centroid

            dxs.append(t.x - o.x)
            dys.append(t.y - o.y)

    mdx = statistics.median(dxs)
    mdy = statistics.median(dys)

    shifted = official_u.copy()
    shifted["geometry"] = shifted.geometry.apply(
        lambda g: translate(g, mdx, mdy)
    )

    preds = shifted.to_crs("EPSG:4326")

    status = []
    confidence = []
    notes = []

    for _, row in village.plots.iterrows():

        map_area = row.get("map_area_sqm")
        rec_area = row.get("recorded_area_sqm")

        if rec_area is None or rec_area == 0:
            status.append("flagged")
            confidence.append(None)
            notes.append("missing recorded area")
            continue

        ratio = map_area / rec_area

        if 0.8 <= ratio <= 1.2:
            status.append("corrected")
            confidence.append(0.90)
            notes.append("good area agreement")

        elif 0.6 <= ratio <= 1.4:
            status.append("corrected")
            confidence.append(0.65)
            notes.append("moderate area agreement")

        else:
            status.append("flagged")
            confidence.append(None)
            notes.append("large area mismatch")

    preds["status"] = status
    preds["confidence"] = confidence
    preds["method_note"] = notes

    return preds[
        [
            "plot_number",
            "status",
            "confidence",
            "method_note",
            "geometry",
        ]
    ]


def main():

    village_dir = "data/34855_vadnerbhairav_chandavad_nashik"

    village = load(village_dir)

    preds = smart_shift(village)

    out = write_predictions(
        Path(village_dir) / "predictions.geojson",
        preds,
    )

    print("Saved:", out)

    print()
    print(score(preds, village))


if __name__ == "__main__":
    main()