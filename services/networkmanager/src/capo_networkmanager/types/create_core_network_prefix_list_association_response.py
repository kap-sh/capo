"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateCoreNetworkPrefixListAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.prefix_list_arn


class CreateCoreNetworkPrefixListAssociationResponse(TypedDict, closed=True):
    core_network_id: NotRequired[
        "capo_networkmanager.types.core_network_id.CoreNetworkId"
    ]
    """<p>The ID of the core network associated with the prefix list.</p>"""
    prefix_list_arn: NotRequired[
        "capo_networkmanager.types.prefix_list_arn.PrefixListArn"
    ]
    """<p>The ARN of the prefix list that was associated with the core network.</p>"""
    prefix_list_alias: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The alias of the prefix list association, if provided.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCoreNetworkPrefixListAssociationResponse:
    out: CreateCoreNetworkPrefixListAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    if data.get("PrefixListArn") is not None:
        out["prefix_list_arn"] = data["PrefixListArn"]
    if data.get("PrefixListAlias") is not None:
        out["prefix_list_alias"] = data["PrefixListAlias"]
    return out
