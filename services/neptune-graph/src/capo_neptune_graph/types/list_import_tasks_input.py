"""Generated from Smithy shape ``com.amazonaws.neptunegraph#ListImportTasksInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune_graph.types.graph_identifier
    import capo_neptune_graph.types.max_results
    import capo_neptune_graph.types.pagination_token


class ListImportTasksInput(TypedDict, closed=True):
    graph_identifier: NotRequired[
        "capo_neptune_graph.types.graph_identifier.GraphIdentifier"
    ]
    """<p>The unique identifier of the Neptune Analytics graph. When provided, the service returns only import tasks associated with this graph. If not specified, the service returns all import tasks.</p>"""
    next_token: NotRequired["capo_neptune_graph.types.pagination_token.PaginationToken"]
    """<p>Pagination token used to paginate output.</p> <p>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve.</p>"""
    max_results: NotRequired["capo_neptune_graph.types.max_results.MaxResults"]
    """<p>The total number of records to return in the command's output.</p> <p>If the total number of records available is more than the value specified, <code>nextToken</code> is provided in the command's output. To resume pagination, provide the <code>nextToken</code> output value in the <code>nextToken</code> argument of a subsequent command. Do not use the <code>nextToken</code> response element directly outside of the Amazon CLI.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListImportTasksInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListImportTasksInput:
    out: ListImportTasksInput = {}  # type: ignore[typeddict-item]
    if data.get("graphIdentifier") is not None:
        out["graph_identifier"] = data["graphIdentifier"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
