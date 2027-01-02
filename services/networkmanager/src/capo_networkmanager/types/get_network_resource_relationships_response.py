"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetNetworkResourceRelationshipsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.relationship_list


class GetNetworkResourceRelationshipsResponse(TypedDict, closed=True):
    relationships: NotRequired[
        "capo_networkmanager.types.relationship_list.RelationshipList"
    ]
    """<p>The resource relationships.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNetworkResourceRelationshipsResponse:
    out: GetNetworkResourceRelationshipsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Relationships") is not None:
        import capo_networkmanager.types.relationship_list

        out["relationships"] = (
            capo_networkmanager.types.relationship_list._deserialize_json(
                data["Relationships"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
