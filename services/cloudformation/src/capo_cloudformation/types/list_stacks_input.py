"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListStacksInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.stack_status_filter


class ListStacksInput(TypedDict, closed=True):
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    stack_status_filter: NotRequired[
        "capo_cloudformation.types.stack_status_filter.StackStatusFilter"
    ]
    """<p>Stack status to use as a filter. Specify one or more stack status codes to list only stacks with the specified status codes. For a complete list of stack status codes, see the <code>StackStatus</code> parameter of the <a>Stack</a> data type.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListStacksInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "stack_status_filter" in value:
        import capo_cloudformation.types.stack_status_filter

        capo_cloudformation.types.stack_status_filter._serialize_query(
            value["stack_status_filter"], pairs, f"{key_prefix}StackStatusFilter"
        )
