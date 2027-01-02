"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListStackRefactorsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.max_results
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.stack_refactor_execution_status_filter


class ListStackRefactorsInput(TypedDict, closed=True):
    execution_status_filter: NotRequired[
        "capo_cloudformation.types.stack_refactor_execution_status_filter.StackRefactorExecutionStatusFilter"
    ]
    """<p>Execution status to use as a filter. Specify one or more execution status codes to list only stack refactors with the specified execution status codes.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_results: NotRequired["capo_cloudformation.types.max_results.MaxResults"]
    """<p>The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a <code>NextToken</code> value that you can assign to the <code>NextToken</code> request parameter to get the next set of results.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListStackRefactorsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "execution_status_filter" in value:
        import capo_cloudformation.types.stack_refactor_execution_status_filter

        capo_cloudformation.types.stack_refactor_execution_status_filter._serialize_query(
            value["execution_status_filter"],
            pairs,
            f"{key_prefix}ExecutionStatusFilter",
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
