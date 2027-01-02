"""Generated from Smithy shape ``com.amazonaws.ec2#SupportedRegionDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class SupportedRegionDetail(TypedDict, closed=True):
    region: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region code.</p>"""
    service_state: NotRequired["capo_ec2.types.string.String"]
    """<p>The service state. The possible values are <code>Pending</code>, <code>Available</code>, <code>Deleting</code>, <code>Deleted</code>, <code>Failed</code>, and <code>Closed</code>.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SupportedRegionDetail:
    out: SupportedRegionDetail = {}  # type: ignore[typeddict-item]
    child_region = el.find("region")
    if child_region is not None:
        out["region"] = str(child_region.text or "")
    child_service_state = el.find("serviceState")
    if child_service_state is not None:
        out["service_state"] = str(child_service_state.text or "")
    return out
