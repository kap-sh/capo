"""Generated from Smithy shape ``com.amazonaws.route53#GetGeoLocationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.geo_location_details


class GetGeoLocationResponse(TypedDict, closed=True):
    geo_location_details: "capo_route_53.types.geo_location_details.GeoLocationDetails"
    """<p>A complex type that contains the codes and full continent, country, and subdivision names for the specified geolocation code.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetGeoLocationResponse:
    out: GetGeoLocationResponse = {}  # type: ignore[typeddict-item]
    child_geo_location_details = el.find("GeoLocationDetails")
    if child_geo_location_details is not None:
        import capo_route_53.types.geo_location_details

        out["geo_location_details"] = (
            capo_route_53.types.geo_location_details._deserialize_xml(
                child_geo_location_details
            )
        )
    else:
        raise DeserializationError(
            "GetGeoLocationResponse.geo_location_details required"
        )
    return out
