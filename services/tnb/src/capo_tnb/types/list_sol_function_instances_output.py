"""Generated from Smithy shape ``com.amazonaws.tnb#ListSolFunctionInstancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.list_sol_function_instance_resources
    import capo_tnb.types.pagination_token


class ListSolFunctionInstancesOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_tnb.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""
    function_instances: NotRequired[
        "capo_tnb.types.list_sol_function_instance_resources.ListSolFunctionInstanceResources"
    ]
    """<p>Network function instances.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSolFunctionInstancesOutput:
    out: ListSolFunctionInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("functionInstances") is not None:
        import capo_tnb.types.list_sol_function_instance_resources

        out["function_instances"] = (
            capo_tnb.types.list_sol_function_instance_resources._deserialize_json(
                data["functionInstances"]
            )
        )
    return out
