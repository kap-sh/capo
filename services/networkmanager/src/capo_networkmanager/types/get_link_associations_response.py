"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetLinkAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.link_association_list
    import capo_networkmanager.types.next_token


class GetLinkAssociationsResponse(TypedDict, closed=True):
    link_associations: NotRequired[
        "capo_networkmanager.types.link_association_list.LinkAssociationList"
    ]
    """<p>The link associations.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLinkAssociationsResponse:
    out: GetLinkAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LinkAssociations") is not None:
        import capo_networkmanager.types.link_association_list

        out["link_associations"] = (
            capo_networkmanager.types.link_association_list._deserialize_json(
                data["LinkAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
