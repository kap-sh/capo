"""Generated from Smithy shape ``com.amazonaws.datazone#ListNotebookRunsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.notebook_run_summary_list
    import capo_datazone.types.pagination_token


class ListNotebookRunsOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_datazone.types.notebook_run_summary_list.NotebookRunSummaryList"
    ]
    """<p>The results of the <code>ListNotebookRuns</code> action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of notebook runs is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of notebook runs, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListNotebookRuns</code> to list the next set of notebook runs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNotebookRunsOutput:
    out: ListNotebookRunsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.notebook_run_summary_list

        out["items"] = capo_datazone.types.notebook_run_summary_list._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
