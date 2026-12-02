"""Generated from Smithy shape ``com.amazonaws.assurance#ListTasksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.pagination_token
    import capo_assurance.types.task_summary_list


class ListTasksOutput(TypedDict, closed=True):
    tasks: "capo_assurance.types.task_summary_list.TaskSummaryList"
    """<p>The list of tasks.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListTasksOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.task_summary_list

    out["tasks"] = capo_assurance.types.task_summary_list.serialize_cbor(value["tasks"])
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListTasksOutput:
    out: ListTasksOutput = {}  # type: ignore[typeddict-item]
    if data.get("tasks") is not None:
        import capo_assurance.types.task_summary_list

        out["tasks"] = capo_assurance.types.task_summary_list.deserialize_cbor(
            data["tasks"]
        )
    else:
        out["tasks"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
