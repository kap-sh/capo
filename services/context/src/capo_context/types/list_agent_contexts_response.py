"""Generated from Smithy shape ``com.amazonaws.context#ListAgentContextsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_summary_list
    import capo_context.types.pagination_token


class ListAgentContextsResponse(TypedDict, closed=True):
    items: "capo_context.types.agent_context_summary_list.AgentContextSummaryList"
    """<p>The agent contexts in your account, as summaries, most recently updated first.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Pagination cursor for the next page. Absent when no more results exist.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAgentContextsResponse:
    out: ListAgentContextsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_context.types.agent_context_summary_list

        out["items"] = capo_context.types.agent_context_summary_list._deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
