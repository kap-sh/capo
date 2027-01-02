"""Generated from Smithy shape ``com.amazonaws.context#ListTasksResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.pagination_token
    import capo_context.types.task_summary_list


class ListTasksResponse(TypedDict, closed=True):
    items: "capo_context.types.task_summary_list.TaskSummaryList"
    """<p>The tasks. Always present, and empty when there are none.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>The token for the next page of results. Absent on the last page.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListTasksResponse:
    out: ListTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_context.types.task_summary_list

        out["items"] = capo_context.types.task_summary_list._deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListTasksResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_context.types.task_summary_list

        out["items"] = capo_context.types.task_summary_list._redact_sensitive(
            value["items"]
        )
    return out
