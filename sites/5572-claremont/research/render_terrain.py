"""Render a local USGS DEM crop with the county parcel outlined in red.

Run with rasterio, numpy, Pillow, and pyproj installed. The input is the
unaltered 2 km window saved from USGS tile x56y419, EPSG:26910, 1 m cells.
The map uses one light source (315 degree azimuth, 45 degree altitude),
with no vertical exaggeration. It represents modern terrain, not an
inferred historic creek, road, or building footprint.
"""
from pathlib import Path
import json
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pyproj import Transformer
import rasterio

ROOT = Path(__file__).resolve().parent
with rasterio.open(ROOT / "sources/usgs-claremont-dem-2km.tif") as src:
    dem = src.read(1)
    transform, crs, resolution = src.transform, src.crs, src.res
    assert dem.shape == (2000, 2000)
    assert np.isfinite(dem).all() and dem.min() > -100
    dy, dx = np.gradient(dem.astype(float), *resolution)
    north_gradient = -dy
    azimuth, altitude = math.radians(315), math.radians(45)
    light = (
        math.sin(azimuth) * math.cos(altitude),
        math.cos(azimuth) * math.cos(altitude),
        math.sin(altitude),
    )
    shade = (-dx * light[0] - north_gradient * light[1] + light[2])
    shade /= np.sqrt(1 + dx * dx + north_gradient * north_gradient)
    pixels = np.uint8(255 * np.clip(shade, 0, 1))
    image = Image.fromarray(pixels).convert("RGB").resize((1600, 1600))
    canvas = Image.new("RGB", (1600, 1790), "#f4f0e7")
    canvas.paste(image, (0, 90))
    draw = ImageDraw.Draw(canvas)
    font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"
    font = ImageFont.truetype(font_path, 28)
    small = ImageFont.truetype(font_path, 23)
    draw.text((30, 22), "Terrain around 5572 Claremont Avenue", font=font, fill="#242424")
    ring = json.loads((ROOT / "sources/county-parcel.json").read_text())["features"][0]["geometry"]["rings"][0]
    project = Transformer.from_crs("EPSG:4326", crs, always_xy=True)
    outline = []
    for lon, lat in ring:
        easting, northing = project.transform(lon, lat)
        column, row = ~transform * (easting, northing)
        outline.append((column * .8, row * .8 + 90))
    assert all(0 < x < 1600 and 90 < y < 1690 for x, y in outline)
    draw.line(outline, fill="white", width=8, joint="curve")
    draw.line(outline, fill="#dc1717", width=4, joint="curve")
    x, y = outline[0]
    draw.text((x + 25, y - 38), "5572 lot", font=font, fill="#bb0808", stroke_width=2, stroke_fill="white")
    draw.line((1500, 250, 1500, 140), fill="white", width=8)
    draw.line((1500, 250, 1500, 140), fill="#222222", width=3)
    draw.polygon([(1500, 130), (1490, 154), (1510, 154)], fill="#222222")
    draw.text((1410, 270), "Grid north", font=small, fill="#222222", stroke_width=2, stroke_fill="white")
    draw.line((60, 1620, 460, 1620), fill="white", width=12)
    draw.line((60, 1620, 460, 1620), fill="#222222", width=4)
    draw.text((160, 1630), "500 meters", font=small, fill="#222222", stroke_width=2, stroke_fill="white")
    draw.text((30, 1710), "USGS 1 m lidar-derived DEM | Source metadata: 2019–2021; published 2022", font=small, fill="#333333")
    draw.text((30, 1750), "Rendered December 3, 2026 | Red outline: modern county lot, not a building footprint", font=small, fill="#333333")
    canvas.save(ROOT / "terrain-parcel-preview.png")
    summary = {
        "crs": str(crs), "bounds": list(src.bounds), "resolution_m": list(resolution),
        "width": src.width, "height": src.height,
        "minimum_elevation_m": float(dem.min()), "maximum_elevation_m": float(dem.max()),
        "sun_azimuth_degrees": 315, "sun_altitude_degrees": 45,
        "vertical_exaggeration": 1, "parcel_apn": "14-1258-57",
        "parcel_outline_pixels": outline,
    }
    (ROOT / "sources/terrain-render-metadata.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary))
