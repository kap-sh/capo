"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListLifecycleExecutionResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution_id
    import capo_imagebuilder.types.lifecycle_execution_resource_list
    import capo_imagebuilder.types.lifecycle_execution_state
    import capo_imagebuilder.types.pagination_token


class ListLifecycleExecutionResourcesResponse(TypedDict, closed=True):
    lifecycle_execution_id: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_id.LifecycleExecutionId"
    ]
    """<p>The unique identifier for the runtime instance of the lifecycle policy.</p>"""
    lifecycle_execution_state: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_state.LifecycleExecutionState"
    ]
    """<p>The current state of the lifecycle runtime instance.</p>"""
    resources: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_resource_list.LifecycleExecutionResourceList"
    ]
    """<p>A list of resources that were identified for lifecycle actions.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLifecycleExecutionResourcesResponse:
    out: ListLifecycleExecutionResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecycleExecutionId") is not None:
        out["lifecycle_execution_id"] = data["lifecycleExecutionId"]
    if data.get("lifecycleExecutionState") is not None:
        import capo_imagebuilder.types.lifecycle_execution_state

        out["lifecycle_execution_state"] = (
            capo_imagebuilder.types.lifecycle_execution_state._deserialize_json(
                data["lifecycleExecutionState"]
            )
        )
    if data.get("resources") is not None:
        import capo_imagebuilder.types.lifecycle_execution_resource_list

        out["resources"] = (
            capo_imagebuilder.types.lifecycle_execution_resource_list._deserialize_json(
                data["resources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
