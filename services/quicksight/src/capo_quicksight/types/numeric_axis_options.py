"""Generated from Smithy shape ``com.amazonaws.quicksight#NumericAxisOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.axis_display_range
    import capo_quicksight.types.axis_scale


class NumericAxisOptions(TypedDict, closed=True):
    scale: NotRequired["capo_quicksight.types.axis_scale.AxisScale"]
    """<p>The scale setup of a numeric axis.</p>"""
    range: NotRequired["capo_quicksight.types.axis_display_range.AxisDisplayRange"]
    """<p>The range setup of a numeric axis.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NumericAxisOptions) -> dict:
    out: dict = {}
    if "scale" in value:
        import capo_quicksight.types.axis_scale

        out["Scale"] = capo_quicksight.types.axis_scale._serialize_json(value["scale"])
    if "range" in value:
        import capo_quicksight.types.axis_display_range

        out["Range"] = capo_quicksight.types.axis_display_range._serialize_json(
            value["range"]
        )
    return out


def _deserialize_json(data: dict) -> NumericAxisOptions:
    out: NumericAxisOptions = {}  # type: ignore[typeddict-item]
    if data.get("Scale") is not None:
        import capo_quicksight.types.axis_scale

        out["scale"] = capo_quicksight.types.axis_scale._deserialize_json(data["Scale"])
    if data.get("Range") is not None:
        import capo_quicksight.types.axis_display_range

        out["range"] = capo_quicksight.types.axis_display_range._deserialize_json(
            data["Range"]
        )
    return out
