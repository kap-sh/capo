"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListInterfaceRelationshipsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.interface_relationship_summaries
    import capo_iotsitewise.types.next_token


class ListInterfaceRelationshipsResponse(TypedDict, closed=True):
    interface_relationship_summaries: "capo_iotsitewise.types.interface_relationship_summaries.InterfaceRelationshipSummaries"
    """<p>A list that summarizes each interface relationship.</p>"""
    next_token: NotRequired["capo_iotsitewise.types.next_token.NextToken"]
    """<p>The token for the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInterfaceRelationshipsResponse:
    out: ListInterfaceRelationshipsResponse = {}  # type: ignore[typeddict-item]
    if data.get("interfaceRelationshipSummaries") is not None:
        import capo_iotsitewise.types.interface_relationship_summaries

        out["interface_relationship_summaries"] = (
            capo_iotsitewise.types.interface_relationship_summaries._deserialize_json(
                data["interfaceRelationshipSummaries"]
            )
        )
    else:
        out["interface_relationship_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
