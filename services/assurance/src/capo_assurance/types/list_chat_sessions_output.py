"""Generated from Smithy shape ``com.amazonaws.assurance#ListChatSessionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.chat_session_summary_list
    import capo_assurance.types.pagination_token


class ListChatSessionsOutput(TypedDict, closed=True):
    sessions: "capo_assurance.types.chat_session_summary_list.ChatSessionSummaryList"
    """<p>The list of chat session summaries.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListChatSessionsOutput:
    out: ListChatSessionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("sessions") is not None:
        import capo_assurance.types.chat_session_summary_list

        out["sessions"] = (
            capo_assurance.types.chat_session_summary_list._deserialize_cbor(
                data["sessions"]
            )
        )
    else:
        out["sessions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
