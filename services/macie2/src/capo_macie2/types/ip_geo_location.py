"""Generated from Smithy shape ``com.amazonaws.macie2#IpGeoLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__double


class IpGeoLocation(TypedDict, closed=True):
    lat: NotRequired["capo_macie2.types.__double.__double"]
    """<p>The latitude coordinate of the location, rounded to four decimal places.</p>"""
    lon: NotRequired["capo_macie2.types.__double.__double"]
    """<p>The longitude coordinate of the location, rounded to four decimal places.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IpGeoLocation:
    out: IpGeoLocation = {}  # type: ignore[typeddict-item]
    if data.get("lat") is not None:
        out["lat"] = float(data["lat"])
    if data.get("lon") is not None:
        out["lon"] = float(data["lon"])
    return out
