"""Generated from Smithy shape ``com.amazonaws.pinpoint#SegmentLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.gps_point_dimension
    import capo_pinpoint.types.set_dimension


class SegmentLocation(TypedDict, closed=True):
    country: NotRequired["capo_pinpoint.types.set_dimension.SetDimension"]
    """<p>The country or region code, in ISO 3166-1 alpha-2 format, for the segment.</p>"""
    gps_point: NotRequired["capo_pinpoint.types.gps_point_dimension.GPSPointDimension"]
    """<p>The GPS location and range for the segment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentLocation) -> dict:
    out: dict = {}
    if "country" in value:
        import capo_pinpoint.types.set_dimension

        out["Country"] = capo_pinpoint.types.set_dimension._serialize_json(
            value["country"]
        )
    if "gps_point" in value:
        import capo_pinpoint.types.gps_point_dimension

        out["GPSPoint"] = capo_pinpoint.types.gps_point_dimension._serialize_json(
            value["gps_point"]
        )
    return out


def _deserialize_json(data: dict) -> SegmentLocation:
    out: SegmentLocation = {}  # type: ignore[typeddict-item]
    if data.get("Country") is not None:
        import capo_pinpoint.types.set_dimension

        out["country"] = capo_pinpoint.types.set_dimension._deserialize_json(
            data["Country"]
        )
    if data.get("GPSPoint") is not None:
        import capo_pinpoint.types.gps_point_dimension

        out["gps_point"] = capo_pinpoint.types.gps_point_dimension._deserialize_json(
            data["GPSPoint"]
        )
    return out
