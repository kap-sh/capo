"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListChangeSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.change_set_summary_list
    import capo_marketplace_catalog.types.next_token


class ListChangeSetsResponse(TypedDict, closed=True):
    change_set_summary_list: NotRequired[
        "capo_marketplace_catalog.types.change_set_summary_list.ChangeSetSummaryList"
    ]
    """<p> Array of <code>ChangeSetSummaryListItem</code> objects.</p>"""
    next_token: NotRequired["capo_marketplace_catalog.types.next_token.NextToken"]
    """<p>The value of the next token, if it exists. Null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListChangeSetsResponse:
    out: ListChangeSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChangeSetSummaryList") is not None:
        import capo_marketplace_catalog.types.change_set_summary_list

        out["change_set_summary_list"] = (
            capo_marketplace_catalog.types.change_set_summary_list._deserialize_json(
                data["ChangeSetSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
