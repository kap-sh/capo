"""Generated from Smithy shape ``com.amazonaws.route53#LocationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.cidr_location_name_default_allowed


class LocationSummary(TypedDict, closed=True):
    location_name: NotRequired[
        "capo_route_53.types.cidr_location_name_default_allowed.CidrLocationNameDefaultAllowed"
    ]
    """<p>A string that specifies a location name.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> LocationSummary:
    out: LocationSummary = {}  # type: ignore[typeddict-item]
    child_location_name = el.find("LocationName")
    if child_location_name is not None:
        out["location_name"] = str(child_location_name.text or "")
    return out
