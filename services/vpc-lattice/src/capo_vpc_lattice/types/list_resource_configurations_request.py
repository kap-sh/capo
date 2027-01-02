"""Generated from Smithy shape ``com.amazonaws.vpclattice#ListResourceConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.domain_verification_identifier
    import capo_vpc_lattice.types.max_results
    import capo_vpc_lattice.types.next_token
    import capo_vpc_lattice.types.resource_configuration_identifier
    import capo_vpc_lattice.types.resource_gateway_identifier


class ListResourceConfigurationsRequest(TypedDict, closed=True):
    resource_gateway_identifier: NotRequired[
        "capo_vpc_lattice.types.resource_gateway_identifier.ResourceGatewayIdentifier"
    ]
    """<p>The ID of the resource gateway for the resource configuration.</p>"""
    resource_configuration_group_identifier: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_identifier.ResourceConfigurationIdentifier"
    ]
    """<p>The ID of the resource configuration of type <code>Group</code>.</p>"""
    domain_verification_identifier: NotRequired[
        "capo_vpc_lattice.types.domain_verification_identifier.DomainVerificationIdentifier"
    ]
    """<p> The domain verification ID. </p>"""
    max_results: NotRequired["capo_vpc_lattice.types.max_results.MaxResults"]
    """<p>The maximum page size.</p>"""
    next_token: NotRequired["capo_vpc_lattice.types.next_token.NextToken"]
    """<p>A pagination token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListResourceConfigurationsRequest) -> dict:
    out: dict = {}
    return out
