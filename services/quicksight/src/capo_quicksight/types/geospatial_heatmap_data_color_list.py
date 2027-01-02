"""Generated from Smithy shape ``com.amazonaws.quicksight#GeospatialHeatmapDataColorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.geospatial_heatmap_data_color

GeospatialHeatmapDataColorList: TypeAlias = list[
    "capo_quicksight.types.geospatial_heatmap_data_color.GeospatialHeatmapDataColor"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeospatialHeatmapDataColorList) -> list:
    import capo_quicksight.types.geospatial_heatmap_data_color

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.geospatial_heatmap_data_color._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> GeospatialHeatmapDataColorList:
    import capo_quicksight.types.geospatial_heatmap_data_color

    out: GeospatialHeatmapDataColorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.geospatial_heatmap_data_color._deserialize_json(item)
        )
    return out
