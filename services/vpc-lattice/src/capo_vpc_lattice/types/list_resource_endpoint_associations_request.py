"""Generated from Smithy shape ``com.amazonaws.vpclattice#ListResourceEndpointAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.max_results
    import capo_vpc_lattice.types.next_token
    import capo_vpc_lattice.types.resource_configuration_identifier
    import capo_vpc_lattice.types.resource_endpoint_association_identifier
    import capo_vpc_lattice.types.vpc_endpoint_id
    import capo_vpc_lattice.types.vpc_endpoint_owner


class ListResourceEndpointAssociationsRequest(TypedDict, closed=True):
    resource_configuration_identifier: "capo_vpc_lattice.types.resource_configuration_identifier.ResourceConfigurationIdentifier"
    """<p>The ID for the resource configuration associated with the VPC endpoint.</p>"""
    resource_endpoint_association_identifier: NotRequired[
        "capo_vpc_lattice.types.resource_endpoint_association_identifier.ResourceEndpointAssociationIdentifier"
    ]
    """<p>The ID of the association.</p>"""
    vpc_endpoint_id: NotRequired["capo_vpc_lattice.types.vpc_endpoint_id.VpcEndpointId"]
    """<p>The ID of the VPC endpoint in the association.</p>"""
    vpc_endpoint_owner: NotRequired[
        "capo_vpc_lattice.types.vpc_endpoint_owner.VpcEndpointOwner"
    ]
    """<p>The owner of the VPC endpoint in the association.</p>"""
    max_results: NotRequired["capo_vpc_lattice.types.max_results.MaxResults"]
    """<p>The maximum page size.</p>"""
    next_token: NotRequired["capo_vpc_lattice.types.next_token.NextToken"]
    """<p>A pagination token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListResourceEndpointAssociationsRequest) -> dict:
    out: dict = {}
    return out
