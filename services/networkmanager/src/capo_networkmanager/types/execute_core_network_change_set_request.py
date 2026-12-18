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
def serialize_json(value: ExecuteCoreNetworkChangeSetRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ExecuteCoreNetworkChangeSetRequest:
    out: ExecuteCoreNetworkChangeSetRequest = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    else:
        out["core_network_id"] = ""
    if data.get("PolicyVersionId") is not None:
        out["policy_version_id"] = data["PolicyVersionId"]
    else:
        out["policy_version_id"] = 0
    return out
