"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListCoreNetworkPolicyVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_policy_version_list
    import capo_networkmanager.types.next_token


class ListCoreNetworkPolicyVersionsResponse(TypedDict, closed=True):
    core_network_policy_versions: NotRequired[
        "capo_networkmanager.types.core_network_policy_version_list.CoreNetworkPolicyVersionList"
    ]
    """<p>Describes core network policy versions.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoreNetworkPolicyVersionsResponse:
    out: ListCoreNetworkPolicyVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkPolicyVersions") is not None:
        import capo_networkmanager.types.core_network_policy_version_list

        out["core_network_policy_versions"] = (
            capo_networkmanager.types.core_network_policy_version_list._deserialize_json(
                data["CoreNetworkPolicyVersions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
