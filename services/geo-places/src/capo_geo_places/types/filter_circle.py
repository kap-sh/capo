"""Generated from Smithy shape ``com.amazonaws.geoplaces#FilterCircle``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_geo_places.types.distance_meters
    import capo_geo_places.types.position


class FilterCircle(TypedDict, closed=True):
    center: "capo_geo_places.types.position.Position"
    """<p>The center position in World Geodetic System (WGS 84) format: [longitude, latitude].</p>"""
    radius: "capo_geo_places.types.distance_meters.DistanceMeters"
    """<p> The radius, in meters, of the <code>FilterCircle</code>. For <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers,<code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions support only up to a maximum value of 300,000. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FilterCircle) -> dict:
    out: dict = {}
    import capo_geo_places.types.position

    out["Center"] = capo_geo_places.types.position._serialize_json(value["center"])
    out["Radius"] = value["radius"]
    return out
