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
def serialize_json(value: DeleteCoreNetworkPolicyVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteCoreNetworkPolicyVersionRequest:
    out: DeleteCoreNetworkPolicyVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    else:
        out["core_network_id"] = ""
    if data.get("PolicyVersionId") is not None:
        out["policy_version_id"] = data["PolicyVersionId"]
    else:
        out["policy_version_id"] = 0
    return out
