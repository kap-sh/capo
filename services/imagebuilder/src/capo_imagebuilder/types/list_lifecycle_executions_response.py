"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListLifecycleExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_executions_list
    import capo_imagebuilder.types.pagination_token


class ListLifecycleExecutionsResponse(TypedDict, closed=True):
    lifecycle_executions: NotRequired[
        "capo_imagebuilder.types.lifecycle_executions_list.LifecycleExecutionsList"
    ]
    """<p>A list of lifecycle runtime instances for the specified resource.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLifecycleExecutionsResponse:
    out: ListLifecycleExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecycleExecutions") is not None:
        import capo_imagebuilder.types.lifecycle_executions_list

        out["lifecycle_executions"] = (
            capo_imagebuilder.types.lifecycle_executions_list._deserialize_json(
                data["lifecycleExecutions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
