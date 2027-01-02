"""Generated from Smithy shape ``com.amazonaws.guardduty#GeoLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.double


class GeoLocation(TypedDict, closed=True):
    lat: NotRequired["capo_guardduty.types.double.Double"]
    """<p>The latitude information of the remote IP address.</p>"""
    lon: NotRequired["capo_guardduty.types.double.Double"]
    """<p>The longitude information of the remote IP address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GeoLocation:
    out: GeoLocation = {}  # type: ignore[typeddict-item]
    if data.get("lat") is not None:
        out["lat"] = float(data["lat"])
    if data.get("lon") is not None:
        out["lon"] = float(data["lon"])
    return out
