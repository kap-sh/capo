"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListEntitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.entity_summary_list
    import capo_marketplace_catalog.types.next_token


class ListEntitiesResponse(TypedDict, closed=True):
    entity_summary_list: NotRequired[
        "capo_marketplace_catalog.types.entity_summary_list.EntitySummaryList"
    ]
    """<p>Array of <code>EntitySummary</code> objects.</p>"""
    next_token: NotRequired["capo_marketplace_catalog.types.next_token.NextToken"]
    """<p>The value of the next token if it exists. Null if there is no more result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEntitiesResponse:
    out: ListEntitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EntitySummaryList") is not None:
        import capo_marketplace_catalog.types.entity_summary_list

        out["entity_summary_list"] = (
            capo_marketplace_catalog.types.entity_summary_list._deserialize_json(
                data["EntitySummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
