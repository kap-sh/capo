"""Generated from Smithy shape ``com.amazonaws.vpclattice#CreateServiceNetworkServiceAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.client_token
    import capo_vpc_lattice.types.service_identifier
    import capo_vpc_lattice.types.service_network_identifier
    import capo_vpc_lattice.types.tag_map


class CreateServiceNetworkServiceAssociationRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_vpc_lattice.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails.</p>"""
    service_identifier: "capo_vpc_lattice.types.service_identifier.ServiceIdentifier"
    """<p>The ID or ARN of the service.</p>"""
    service_network_identifier: (
        "capo_vpc_lattice.types.service_network_identifier.ServiceNetworkIdentifier"
    )
    """<p>The ID or ARN of the service network. You must use an ARN if the resources are in different accounts.</p>"""
    tags: NotRequired["capo_vpc_lattice.types.tag_map.TagMap"]
    """<p>The tags for the association.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateServiceNetworkServiceAssociationRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["serviceIdentifier"] = value["service_identifier"]
    out["serviceNetworkIdentifier"] = value["service_network_identifier"]
    if "tags" in value:
        import capo_vpc_lattice.types.tag_map

        out["tags"] = capo_vpc_lattice.types.tag_map._serialize_json(value["tags"])
    return out
