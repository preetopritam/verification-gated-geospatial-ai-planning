"""Generic geospatial QA utilities for the public demonstration.

These functions are intentionally generic and do not contain the unpublished
candidate-ranking or research optimization implementation.
"""
from __future__ import annotations

from pathlib import Path
import hashlib
from typing import Iterable

import geopandas as gpd
import numpy as np
import rasterio
from pyproj import CRS


def sha256_file(path: str | Path, block_size: int = 1024 * 1024) -> str:
    """Return a SHA-256 digest for a file."""
    path = Path(path)
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(block_size), b""):
            h.update(block)
    return h.hexdigest()


def require_projected_metric_crs(gdf: gpd.GeoDataFrame) -> CRS:
    """Require a projected CRS whose horizontal axes use metre/meter units."""
    if gdf.crs is None:
        raise ValueError("GeoDataFrame has no CRS.")

    crs = CRS.from_user_input(gdf.crs)
    if not crs.is_projected:
        raise ValueError(f"Expected projected CRS, got {crs.to_string()}.")

    horizontal = list(crs.axis_info[:2])
    units = [(axis.unit_name or "").lower() for axis in horizontal]
    factors = [float(axis.unit_conversion_factor) for axis in horizontal]

    names_are_metric = (
        len(units) >= 2
        and all(("metre" in unit or "meter" in unit) for unit in units)
    )
    factors_are_metres = (
        len(factors) >= 2
        and all(abs(factor - 1.0) <= 1e-12 for factor in factors)
    )

    if not (names_are_metric and factors_are_metres):
        raise ValueError(
            "Expected projected horizontal axes expressed directly in metres; "
            f"unit_names={units}, conversion_factors={factors}"
        )
    return crs


def raster_valid_point_fraction(
    raster_path: str | Path,
    points: gpd.GeoDataFrame,
    band: int = 1,
) -> float:
    """Return the fraction of points landing on valid raster pixels.

    Points are reprojected to the raster CRS. Validity requires:
    1) a row/column index inside raster dimensions, and
    2) a non-masked pixel according to the raster mask / NoData definition.

    This is deliberately stronger than a bounding-box-only check.
    """
    if points.empty:
        return 0.0

    with rasterio.open(raster_path) as ds:
        if ds.crs is None:
            raise ValueError("Raster has no CRS.")

        p = points.to_crs(ds.crs)
        coords = [(geom.x, geom.y) for geom in p.geometry]

        valid = []
        for x, y in coords:
            try:
                row, col = ds.index(x, y)
            except Exception:
                valid.append(False)
                continue

            if not (0 <= row < ds.height and 0 <= col < ds.width):
                valid.append(False)
                continue

            value = next(ds.sample([(x, y)], indexes=band, masked=True))
            valid.append(not np.ma.is_masked(value[0]))

        return float(np.mean(valid))


def assert_allowed_categorical_values(
    values: np.ndarray,
    allowed: Iterable[int],
    *,
    allow_nan: bool = True,
) -> None:
    """Validate categorical raster values after harmonization/resampling."""
    arr = np.asarray(values)
    if allow_nan and np.issubdtype(arr.dtype, np.floating):
        arr = arr[~np.isnan(arr)]

    observed = set(np.unique(arr).tolist())
    allowed_set = set(allowed)
    unexpected = observed - allowed_set
    if unexpected:
        raise ValueError(
            f"Unexpected categorical values: {sorted(unexpected)}"
        )
