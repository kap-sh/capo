"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceNetworkEndpointAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_network_arn
    import capo_vpc_lattice.types.timestamp


class ServiceNetworkEndpointAssociation(TypedDict, closed=True):
    vpc_endpoint_id: NotRequired["str"]
    """<p>The ID of the VPC endpoint associated with the service network.</p>"""
    vpc_id: NotRequired["str"]
    """<p>The ID of the VPC for the association.</p>"""
    vpc_endpoint_owner_id: NotRequired["str"]
    """<p>The owner of the VPC endpoint associated with the service network.</p>"""
    id: NotRequired["str"]
    """<p>The ID of the association.</p>"""
    state: NotRequired["str"]
    """<p>The state of the association.</p>"""
    service_network_arn: NotRequired[
        "capo_vpc_lattice.types.service_network_arn.ServiceNetworkArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the service network.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the association was created, in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceNetworkEndpointAssociation:
    out: ServiceNetworkEndpointAssociation = {}  # type: ignore[typeddict-item]
    if data.get("vpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["vpcEndpointId"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("vpcEndpointOwnerId") is not None:
        out["vpc_endpoint_owner_id"] = data["vpcEndpointOwnerId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("serviceNetworkArn") is not None:
        out["service_network_arn"] = data["serviceNetworkArn"]
    if data.get("createdAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["created_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    return out
