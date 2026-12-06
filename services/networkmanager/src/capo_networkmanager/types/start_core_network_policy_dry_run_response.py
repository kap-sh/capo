"""Generated from Smithy shape ``com.amazonaws.networkmanager#StartCoreNetworkPolicyDryRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.dry_run_state
    import capo_networkmanager.types.integer


class StartCoreNetworkPolicyDryRunResponse(TypedDict, closed=True):
    core_network_id: NotRequired[
        "capo_networkmanager.types.core_network_id.CoreNetworkId"
    ]
    """<p>The ID of the core network.</p>"""
    policy_version_id: NotRequired["capo_networkmanager.types.integer.Integer"]
    """<p>The ID of the policy version.</p>"""
    dry_run_state: NotRequired["capo_networkmanager.types.dry_run_state.DryRunState"]
    """<p>The state of the dry run.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartCoreNetworkPolicyDryRunResponse) -> dict:
    out: dict = {}
    if "core_network_id" in value:
        out["CoreNetworkId"] = value["core_network_id"]
    if "policy_version_id" in value:
        out["PolicyVersionId"] = value["policy_version_id"]
    if "dry_run_state" in value:
        import capo_networkmanager.types.dry_run_state

        out["DryRunState"] = capo_networkmanager.types.dry_run_state.serialize_json(
            value["dry_run_state"]
        )
    return out


def deserialize_json(data: dict) -> StartCoreNetworkPolicyDryRunResponse:
    out: StartCoreNetworkPolicyDryRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    if data.get("PolicyVersionId") is not None:
        out["policy_version_id"] = data["PolicyVersionId"]
    if data.get("DryRunState") is not None:
        import capo_networkmanager.types.dry_run_state

        out["dry_run_state"] = capo_networkmanager.types.dry_run_state.deserialize_json(
            data["DryRunState"]
        )
    return out
