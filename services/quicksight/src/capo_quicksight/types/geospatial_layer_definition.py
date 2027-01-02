"""Generated from Smithy shape ``com.amazonaws.quicksight#GeospatialLayerDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.geospatial_line_layer
    import capo_quicksight.types.geospatial_point_layer
    import capo_quicksight.types.geospatial_polygon_layer


class GeospatialLayerDefinition(TypedDict, closed=True):
    point_layer: NotRequired[
        "capo_quicksight.types.geospatial_point_layer.GeospatialPointLayer"
    ]
    """<p>The definition for a point layer.</p>"""
    line_layer: NotRequired[
        "capo_quicksight.types.geospatial_line_layer.GeospatialLineLayer"
    ]
    """<p>The definition for a line layer.</p>"""
    polygon_layer: NotRequired[
        "capo_quicksight.types.geospatial_polygon_layer.GeospatialPolygonLayer"
    ]
    """<p>The definition for a polygon layer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GeospatialLayerDefinition) -> dict:
    out: dict = {}
    if "point_layer" in value:
        import capo_quicksight.types.geospatial_point_layer

        out["PointLayer"] = (
            capo_quicksight.types.geospatial_point_layer._serialize_json(
                value["point_layer"]
            )
        )
    if "line_layer" in value:
        import capo_quicksight.types.geospatial_line_layer

        out["LineLayer"] = capo_quicksight.types.geospatial_line_layer._serialize_json(
            value["line_layer"]
        )
    if "polygon_layer" in value:
        import capo_quicksight.types.geospatial_polygon_layer

        out["PolygonLayer"] = (
            capo_quicksight.types.geospatial_polygon_layer._serialize_json(
                value["polygon_layer"]
            )
        )
    return out


def _deserialize_json(data: dict) -> GeospatialLayerDefinition:
    out: GeospatialLayerDefinition = {}  # type: ignore[typeddict-item]
    if data.get("PointLayer") is not None:
        import capo_quicksight.types.geospatial_point_layer

        out["point_layer"] = (
            capo_quicksight.types.geospatial_point_layer._deserialize_json(
                data["PointLayer"]
            )
        )
    if data.get("LineLayer") is not None:
        import capo_quicksight.types.geospatial_line_layer

        out["line_layer"] = (
            capo_quicksight.types.geospatial_line_layer._deserialize_json(
                data["LineLayer"]
            )
        )
    if data.get("PolygonLayer") is not None:
        import capo_quicksight.types.geospatial_polygon_layer

        out["polygon_layer"] = (
            capo_quicksight.types.geospatial_polygon_layer._deserialize_json(
                data["PolygonLayer"]
            )
        )
    return out
