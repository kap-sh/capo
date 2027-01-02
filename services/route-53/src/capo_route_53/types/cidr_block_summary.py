"""Generated from Smithy shape ``com.amazonaws.route53#CidrBlockSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.cidr
    import capo_route_53.types.cidr_location_name_default_not_allowed


class CidrBlockSummary(TypedDict, closed=True):
    cidr_block: NotRequired["capo_route_53.types.cidr.Cidr"]
    """<p>Value for the CIDR block.</p>"""
    location_name: NotRequired[
        "capo_route_53.types.cidr_location_name_default_not_allowed.CidrLocationNameDefaultNotAllowed"
    ]
    """<p>The location name of the CIDR block.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CidrBlockSummary:
    out: CidrBlockSummary = {}  # type: ignore[typeddict-item]
    child_cidr_block = el.find("CidrBlock")
    if child_cidr_block is not None:
        out["cidr_block"] = str(child_cidr_block.text or "")
    child_location_name = el.find("LocationName")
    if child_location_name is not None:
        out["location_name"] = str(child_location_name.text or "")
    return out
