"""Generated from Smithy shape ``com.amazonaws.networkmanager#ExecuteCoreNetworkChangeSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.integer


class ExecuteCoreNetworkChangeSetRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of a core network.</p>"""
    policy_version_id: "capo_networkmanager.types.integer.Integer"
    """<p>The ID of the policy version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExecuteCoreNetworkChangeSetRequest) -> dict:
    out: dict = {}
    return out
