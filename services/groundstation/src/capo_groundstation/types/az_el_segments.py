"""Generated from Smithy shape ``com.amazonaws.groundstation#AzElSegments``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.angle_units
    import capo_groundstation.types.az_el_segment_list


class AzElSegments(TypedDict, closed=True):
    angle_unit: "capo_groundstation.types.angle_units.AngleUnits"
    """<p>The unit of measure for azimuth and elevation angles. All angles in all segments must use the same unit.</p>"""
    az_el_segment_list: "capo_groundstation.types.az_el_segment_list.AzElSegmentList"
    """<p>List of azimuth elevation segments.</p> <p>Must contain between 1 and 100 segments. Segments must be in chronological order with no overlaps.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AzElSegments) -> dict:
    out: dict = {}
    import capo_groundstation.types.angle_units

    out["angleUnit"] = capo_groundstation.types.angle_units._serialize_json(
        value["angle_unit"]
    )
    import capo_groundstation.types.az_el_segment_list

    out["azElSegmentList"] = (
        capo_groundstation.types.az_el_segment_list._serialize_json(
            value["az_el_segment_list"]
        )
    )
    return out
