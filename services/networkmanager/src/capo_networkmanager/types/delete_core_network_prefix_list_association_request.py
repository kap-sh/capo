"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteCoreNetworkPrefixListAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.prefix_list_arn


class DeleteCoreNetworkPrefixListAssociationRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of the core network from which to delete the prefix list association.</p>"""
    prefix_list_arn: "capo_networkmanager.types.prefix_list_arn.PrefixListArn"
    """<p>The ARN of the prefix list to disassociate from the core network.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCoreNetworkPrefixListAssociationRequest) -> dict:
    out: dict = {}
    return out
