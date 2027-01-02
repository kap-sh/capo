"""Generated from Smithy shape ``com.amazonaws.sesv2#ListReputationEntitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.next_token
    import capo_sesv2.types.reputation_entities_list


class ListReputationEntitiesResponse(TypedDict, closed=True):
    reputation_entities: NotRequired[
        "capo_sesv2.types.reputation_entities_list.ReputationEntitiesList"
    ]
    """<p>An array that contains information about the reputation entities in your account.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional reputation entities to list. To view additional reputation entities, issue another request to <code>ListReputationEntities</code>, and pass this token in the <code>NextToken</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReputationEntitiesResponse:
    out: ListReputationEntitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReputationEntities") is not None:
        import capo_sesv2.types.reputation_entities_list

        out["reputation_entities"] = (
            capo_sesv2.types.reputation_entities_list._deserialize_json(
                data["ReputationEntities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
