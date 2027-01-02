"""Generated from Smithy shape ``com.amazonaws.connect#ListQuickConnectsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.quick_connect_summary_list


class ListQuickConnectsResponse(TypedDict, closed=True):
    quick_connect_summary_list: NotRequired[
        "capo_connect.types.quick_connect_summary_list.QuickConnectSummaryList"
    ]
    """<p>Information about the quick connects.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListQuickConnectsResponse:
    out: ListQuickConnectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("QuickConnectSummaryList") is not None:
        import capo_connect.types.quick_connect_summary_list

        out["quick_connect_summary_list"] = (
            capo_connect.types.quick_connect_summary_list._deserialize_json(
                data["QuickConnectSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
