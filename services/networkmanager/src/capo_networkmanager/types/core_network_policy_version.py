"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkPolicyVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.change_set_state
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.core_network_policy_alias
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.integer


class CoreNetworkPolicyVersion(TypedDict, closed=True):
    core_network_id: NotRequired[
        "capo_networkmanager.types.core_network_id.CoreNetworkId"
    ]
    """<p>The ID of a core network.</p>"""
    policy_version_id: NotRequired["capo_networkmanager.types.integer.Integer"]
    """<p>The ID of the policy version.</p>"""
    alias: NotRequired[
        "capo_networkmanager.types.core_network_policy_alias.CoreNetworkPolicyAlias"
    ]
    """<p>Whether a core network policy is the current policy or the most recently submitted policy.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The description of a core network policy version.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when a core network policy version was created.</p>"""
    change_set_state: NotRequired[
        "capo_networkmanager.types.change_set_state.ChangeSetState"
    ]
    """<p>The status of the policy version change set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoreNetworkPolicyVersion:
    out: CoreNetworkPolicyVersion = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    if data.get("PolicyVersionId") is not None:
        out["policy_version_id"] = data["PolicyVersionId"]
    if data.get("Alias") is not None:
        import capo_networkmanager.types.core_network_policy_alias

        out["alias"] = (
            capo_networkmanager.types.core_network_policy_alias._deserialize_json(
                data["Alias"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("ChangeSetState") is not None:
        import capo_networkmanager.types.change_set_state

        out["change_set_state"] = (
            capo_networkmanager.types.change_set_state._deserialize_json(
                data["ChangeSetState"]
            )
        )
    return out
