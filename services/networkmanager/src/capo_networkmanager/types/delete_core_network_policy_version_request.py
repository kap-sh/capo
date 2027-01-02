"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteCoreNetworkPolicyVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.integer


class DeleteCoreNetworkPolicyVersionRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of a core network for the deleted policy.</p>"""
    policy_version_id: "capo_networkmanager.types.integer.Integer"
    """<p>The version ID of the deleted policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCoreNetworkPolicyVersionRequest) -> dict:
    out: dict = {}
    return out
