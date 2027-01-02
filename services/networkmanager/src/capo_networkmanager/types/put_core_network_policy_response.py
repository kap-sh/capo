"""Generated from Smithy shape ``com.amazonaws.networkmanager#PutCoreNetworkPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_policy


class PutCoreNetworkPolicyResponse(TypedDict, closed=True):
    core_network_policy: NotRequired[
        "capo_networkmanager.types.core_network_policy.CoreNetworkPolicy"
    ]
    """<p>Describes the changed core network policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutCoreNetworkPolicyResponse:
    out: PutCoreNetworkPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkPolicy") is not None:
        import capo_networkmanager.types.core_network_policy

        out["core_network_policy"] = (
            capo_networkmanager.types.core_network_policy._deserialize_json(
                data["CoreNetworkPolicy"]
            )
        )
    return out
