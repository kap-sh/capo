"""Generated from Smithy shape ``com.amazonaws.quicksight#GeospatialCircleSymbolStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.geospatial_circle_radius
    import capo_quicksight.types.geospatial_color
    import capo_quicksight.types.geospatial_line_width


class GeospatialCircleSymbolStyle(TypedDict, closed=True):
    fill_color: NotRequired["capo_quicksight.types.geospatial_color.GeospatialColor"]
    """<p>The color and opacity values for the fill color.</p>"""
    stroke_color: NotRequired["capo_quicksight.types.geospatial_color.GeospatialColor"]
    """<p>The color and opacity values for the stroke color.</p>"""
    stroke_width: NotRequired[
        "capo_quicksight.types.geospatial_line_width.GeospatialLineWidth"
    ]
    """<p>The width of the stroke (border).</p>"""
    circle_radius: NotRequired[
        "capo_quicksight.types.geospatial_circle_radius.GeospatialCircleRadius"
    ]
    """<p>The radius of the circle.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GeospatialCircleSymbolStyle) -> dict:
    out: dict = {}
    if "fill_color" in value:
        import capo_quicksight.types.geospatial_color

        out["FillColor"] = capo_quicksight.types.geospatial_color._serialize_json(
            value["fill_color"]
        )
    if "stroke_color" in value:
        import capo_quicksight.types.geospatial_color

        out["StrokeColor"] = capo_quicksight.types.geospatial_color._serialize_json(
            value["stroke_color"]
        )
    if "stroke_width" in value:
        import capo_quicksight.types.geospatial_line_width

        out["StrokeWidth"] = (
            capo_quicksight.types.geospatial_line_width._serialize_json(
                value["stroke_width"]
            )
        )
    if "circle_radius" in value:
        import capo_quicksight.types.geospatial_circle_radius

        out["CircleRadius"] = (
            capo_quicksight.types.geospatial_circle_radius._serialize_json(
                value["circle_radius"]
            )
        )
    return out


def _deserialize_json(data: dict) -> GeospatialCircleSymbolStyle:
    out: GeospatialCircleSymbolStyle = {}  # type: ignore[typeddict-item]
    if data.get("FillColor") is not None:
        import capo_quicksight.types.geospatial_color

        out["fill_color"] = capo_quicksight.types.geospatial_color._deserialize_json(
            data["FillColor"]
        )
    if data.get("StrokeColor") is not None:
        import capo_quicksight.types.geospatial_color

        out["stroke_color"] = capo_quicksight.types.geospatial_color._deserialize_json(
            data["StrokeColor"]
        )
    if data.get("StrokeWidth") is not None:
        import capo_quicksight.types.geospatial_line_width

        out["stroke_width"] = (
            capo_quicksight.types.geospatial_line_width._deserialize_json(
                data["StrokeWidth"]
            )
        )
    if data.get("CircleRadius") is not None:
        import capo_quicksight.types.geospatial_circle_radius

        out["circle_radius"] = (
            capo_quicksight.types.geospatial_circle_radius._deserialize_json(
                data["CircleRadius"]
            )
        )
    return out
