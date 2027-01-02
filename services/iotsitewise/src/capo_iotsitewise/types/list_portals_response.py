"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListPortalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.next_token
    import capo_iotsitewise.types.portal_summaries


class ListPortalsResponse(TypedDict, closed=True):
    portal_summaries: NotRequired[
        "capo_iotsitewise.types.portal_summaries.PortalSummaries"
    ]
    """<p>A list that summarizes each portal.</p>"""
    next_token: NotRequired["capo_iotsitewise.types.next_token.NextToken"]
    """<p>The token for the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPortalsResponse:
    out: ListPortalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("portalSummaries") is not None:
        import capo_iotsitewise.types.portal_summaries

        out["portal_summaries"] = (
            capo_iotsitewise.types.portal_summaries._deserialize_json(
                data["portalSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
