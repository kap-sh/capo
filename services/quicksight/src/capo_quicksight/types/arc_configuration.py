"""Generated from Smithy shape ``com.amazonaws.quicksight#ArcConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arc_thickness_options
    import capo_quicksight.types.double


class ArcConfiguration(TypedDict, closed=True):
    arc_angle: NotRequired["capo_quicksight.types.double.Double"]
    """<p>The option that determines the arc angle of a <code>GaugeChartVisual</code>.</p>"""
    arc_thickness: NotRequired[
        "capo_quicksight.types.arc_thickness_options.ArcThicknessOptions"
    ]
    """<p>The options that determine the arc thickness of a <code>GaugeChartVisual</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ArcConfiguration) -> dict:
    out: dict = {}
    if "arc_angle" in value:
        out["ArcAngle"] = (
            "NaN"
            if value["arc_angle"] != value["arc_angle"]
            else "Infinity"
            if value["arc_angle"] == float("inf")
            else "-Infinity"
            if value["arc_angle"] == float("-inf")
            else value["arc_angle"]
        )
    if "arc_thickness" in value:
        import capo_quicksight.types.arc_thickness_options

        out["ArcThickness"] = (
            capo_quicksight.types.arc_thickness_options._serialize_json(
                value["arc_thickness"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ArcConfiguration:
    out: ArcConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ArcAngle") is not None:
        out["arc_angle"] = float(data["ArcAngle"])
    if data.get("ArcThickness") is not None:
        import capo_quicksight.types.arc_thickness_options

        out["arc_thickness"] = (
            capo_quicksight.types.arc_thickness_options._deserialize_json(
                data["ArcThickness"]
            )
        )
    return out
