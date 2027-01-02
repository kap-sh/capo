"""Generated from Smithy shape ``com.amazonaws.mgn#ListSourceServerActionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.pagination_token
    import capo_mgn.types.source_server_action_documents


class ListSourceServerActionsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mgn.types.source_server_action_documents.SourceServerActionDocuments"
    ]
    """<p>List of source server post migration custom actions.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>Next token returned when listing source server post migration custom actions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSourceServerActionsResponse:
    out: ListSourceServerActionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_mgn.types.source_server_action_documents

        out["items"] = capo_mgn.types.source_server_action_documents._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
