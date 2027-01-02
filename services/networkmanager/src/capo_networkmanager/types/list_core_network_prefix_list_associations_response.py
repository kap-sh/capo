"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListCoreNetworkPrefixListAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.prefix_list_association_list


class ListCoreNetworkPrefixListAssociationsResponse(TypedDict, closed=True):
    prefix_list_associations: NotRequired[
        "capo_networkmanager.types.prefix_list_association_list.PrefixListAssociationList"
    ]
    """<p>The list of prefix list associations for the core network.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoreNetworkPrefixListAssociationsResponse:
    out: ListCoreNetworkPrefixListAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PrefixListAssociations") is not None:
        import capo_networkmanager.types.prefix_list_association_list

        out["prefix_list_associations"] = (
            capo_networkmanager.types.prefix_list_association_list._deserialize_json(
                data["PrefixListAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
