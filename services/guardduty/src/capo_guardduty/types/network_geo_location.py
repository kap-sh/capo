"""Generated from Smithy shape ``com.amazonaws.guardduty#NetworkGeoLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.double
    import capo_guardduty.types.string


class NetworkGeoLocation(TypedDict, closed=True):
    city: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the city.</p>"""
    country: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the country.</p>"""
    latitude: NotRequired["capo_guardduty.types.double.Double"]
    """<p>The latitude information of the endpoint location.</p>"""
    longitude: NotRequired["capo_guardduty.types.double.Double"]
    """<p>The longitude information of the endpoint location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkGeoLocation:
    out: NetworkGeoLocation = {}  # type: ignore[typeddict-item]
    if data.get("city") is not None:
        out["city"] = data["city"]
    if data.get("country") is not None:
        out["country"] = data["country"]
    if data.get("lat") is not None:
        out["latitude"] = float(data["lat"])
    if data.get("lon") is not None:
        out["longitude"] = float(data["lon"])
    return out
