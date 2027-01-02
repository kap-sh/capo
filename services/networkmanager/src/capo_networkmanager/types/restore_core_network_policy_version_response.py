"""Generated from Smithy shape ``com.amazonaws.networkmanager#RestoreCoreNetworkPolicyVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_policy


class RestoreCoreNetworkPolicyVersionResponse(TypedDict, closed=True):
    core_network_policy: NotRequired[
        "capo_networkmanager.types.core_network_policy.CoreNetworkPolicy"
    ]
    """<p>Describes the restored core network policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RestoreCoreNetworkPolicyVersionResponse:
    out: RestoreCoreNetworkPolicyVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkPolicy") is not None:
        import capo_networkmanager.types.core_network_policy

        out["core_network_policy"] = (
            capo_networkmanager.types.core_network_policy._deserialize_json(
                data["CoreNetworkPolicy"]
            )
        )
    return out
