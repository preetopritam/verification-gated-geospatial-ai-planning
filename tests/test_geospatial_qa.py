from pathlib import Path

import geopandas as gpd
import numpy as np
import pytest
import rasterio
from rasterio.transform import from_origin
from shapely.geometry import Point

from vgsp.geospatial_qa import (
    assert_allowed_categorical_values,
    raster_valid_point_fraction,
    require_projected_metric_crs,
)


def test_metric_crs_accepts_utm():
    gdf = gpd.GeoDataFrame(
        {"id": [1]},
        geometry=[Point(500000, 2500000)],
        crs="EPSG:32646",
    )
    crs = require_projected_metric_crs(gdf)
    assert crs.is_projected


def test_metric_crs_rejects_geographic():
    gdf = gpd.GeoDataFrame(
        {"id": [1]},
        geometry=[Point(91.8, 22.4)],
        crs="EPSG:4326",
    )
    with pytest.raises(ValueError):
        require_projected_metric_crs(gdf)


def test_categorical_validation_rejects_unknown():
    with pytest.raises(ValueError):
        assert_allowed_categorical_values(
            np.array([1, 2, 9]),
            allowed={1, 2, 3, 4},
        )


def test_valid_pixel_fraction_respects_nodata(tmp_path: Path):
    fp = tmp_path / "qa.tif"
    data = np.array(
        [
            [1, 1, 1],
            [1, -9999, 1],
            [1, 1, 1],
        ],
        dtype=np.int16,
    )

    with rasterio.open(
        fp,
        "w",
        driver="GTiff",
        height=3,
        width=3,
        count=1,
        dtype=data.dtype,
        crs="EPSG:32646",
        transform=from_origin(0, 30, 10, 10),
        nodata=-9999,
    ) as ds:
        ds.write(data, 1)

    pts = gpd.GeoDataFrame(
        {"id": [1, 2]},
        geometry=[
            Point(5, 25),   # valid top-left pixel
            Point(15, 15),  # center NoData pixel
        ],
        crs="EPSG:32646",
    )

    assert raster_valid_point_fraction(fp, pts) == 0.5


def test_metric_crs_rejects_projected_feet():
    gdf = gpd.GeoDataFrame(
        {"id": [1]},
        geometry=[Point(1000000, 500000)],
        crs="EPSG:2277",
    )
    with pytest.raises(ValueError):
        require_projected_metric_crs(gdf)
