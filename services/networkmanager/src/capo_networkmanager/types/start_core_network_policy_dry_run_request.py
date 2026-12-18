"""Generated from Smithy shape ``com.amazonaws.networkmanager#StartCoreNetworkPolicyDryRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.client_token
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.integer


class StartCoreNetworkPolicyDryRunRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of the core network.</p>"""
    policy_version_id: "capo_networkmanager.types.integer.Integer"
    """<p>The ID of the policy version for which to start the dry run.</p>"""
    client_token: NotRequired["capo_networkmanager.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If a dry run is already in the <code>PENDING</code> state for the policy version, the service returns the current <code>DryRunState</code> of that dry run and doesn't start another dry run.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartCoreNetworkPolicyDryRunRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> StartCoreNetworkPolicyDryRunRequest:
    out: StartCoreNetworkPolicyDryRunRequest = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    else:
        out["core_network_id"] = ""
    if data.get("PolicyVersionId") is not None:
        out["policy_version_id"] = data["PolicyVersionId"]
    else:
        out["policy_version_id"] = 0
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
