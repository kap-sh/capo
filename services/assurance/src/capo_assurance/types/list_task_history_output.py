"""Generated from Smithy shape ``com.amazonaws.assurance#ListTaskHistoryOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.pagination_token
    import capo_assurance.types.task_history_entry_list


class ListTaskHistoryOutput(TypedDict, closed=True):
    history: "capo_assurance.types.task_history_entry_list.TaskHistoryEntryList"
    """<p>The list of task history entries returned.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListTaskHistoryOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.task_history_entry_list

    out["history"] = capo_assurance.types.task_history_entry_list.serialize_cbor(
        value["history"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListTaskHistoryOutput:
    out: ListTaskHistoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("history") is not None:
        import capo_assurance.types.task_history_entry_list

        out["history"] = capo_assurance.types.task_history_entry_list.deserialize_cbor(
            data["history"]
        )
    else:
        out["history"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListTaskHistoryOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "history" in value:
        import capo_assurance.types.task_history_entry_list

        out["history"] = capo_assurance.types.task_history_entry_list.redact_sensitive(
            value["history"]
        )
    return out
