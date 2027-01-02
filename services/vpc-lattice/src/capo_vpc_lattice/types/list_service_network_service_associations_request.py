"""Generated from Smithy shape ``com.amazonaws.vpclattice#ListServiceNetworkServiceAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.max_results
    import capo_vpc_lattice.types.next_token
    import capo_vpc_lattice.types.service_identifier
    import capo_vpc_lattice.types.service_network_identifier


class ListServiceNetworkServiceAssociationsRequest(TypedDict, closed=True):
    service_network_identifier: NotRequired[
        "capo_vpc_lattice.types.service_network_identifier.ServiceNetworkIdentifier"
    ]
    """<p>The ID or ARN of the service network.</p>"""
    service_identifier: NotRequired[
        "capo_vpc_lattice.types.service_identifier.ServiceIdentifier"
    ]
    """<p>The ID or ARN of the service.</p>"""
    max_results: NotRequired["capo_vpc_lattice.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    next_token: NotRequired["capo_vpc_lattice.types.next_token.NextToken"]
    """<p>A pagination token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListServiceNetworkServiceAssociationsRequest) -> dict:
    out: dict = {}
    return out
