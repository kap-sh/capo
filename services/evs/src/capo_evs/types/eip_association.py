"""Generated from Smithy shape ``com.amazonaws.evs#EipAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.allocation_id
    import capo_evs.types.association_id
    import capo_evs.types.ip_address


class EipAssociation(TypedDict, closed=True):
    association_id: NotRequired["capo_evs.types.association_id.AssociationId"]
    """<p>A unique ID for the elastic IP address association with the VLAN subnet.</p>"""
    allocation_id: NotRequired["capo_evs.types.allocation_id.AllocationId"]
    """<p>The Elastic IP address allocation ID.</p>"""
    ip_address: NotRequired["capo_evs.types.ip_address.IpAddress"]
    """<p>The Elastic IP address.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EipAssociation:
    out: EipAssociation = {}  # type: ignore[typeddict-item]
    if data.get("associationId") is not None:
        out["association_id"] = data["associationId"]
    if data.get("allocationId") is not None:
        out["allocation_id"] = data["allocationId"]
    if data.get("ipAddress") is not None:
        out["ip_address"] = data["ipAddress"]
    return out
