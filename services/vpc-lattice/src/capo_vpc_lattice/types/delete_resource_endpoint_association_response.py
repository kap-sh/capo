"""Generated from Smithy shape ``com.amazonaws.vpclattice#DeleteResourceEndpointAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.resource_configuration_arn
    import capo_vpc_lattice.types.resource_configuration_id
    import capo_vpc_lattice.types.resource_endpoint_association_arn
    import capo_vpc_lattice.types.resource_endpoint_association_id
    import capo_vpc_lattice.types.vpc_endpoint_id


class DeleteResourceEndpointAssociationResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_vpc_lattice.types.resource_endpoint_association_id.ResourceEndpointAssociationId"
    ]
    """<p>The ID of the association.</p>"""
    arn: NotRequired[
        "capo_vpc_lattice.types.resource_endpoint_association_arn.ResourceEndpointAssociationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the association.</p>"""
    resource_configuration_id: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_id.ResourceConfigurationId"
    ]
    """<p>The ID of the resource configuration.</p>"""
    resource_configuration_arn: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_arn.ResourceConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource configuration associated with the VPC endpoint of type resource.</p>"""
    vpc_endpoint_id: NotRequired["capo_vpc_lattice.types.vpc_endpoint_id.VpcEndpointId"]
    """<p>The ID of the resource VPC endpoint that is associated with the resource configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteResourceEndpointAssociationResponse:
    out: DeleteResourceEndpointAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("resourceConfigurationId") is not None:
        out["resource_configuration_id"] = data["resourceConfigurationId"]
    if data.get("resourceConfigurationArn") is not None:
        out["resource_configuration_arn"] = data["resourceConfigurationArn"]
    if data.get("vpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["vpcEndpointId"]
    return out
