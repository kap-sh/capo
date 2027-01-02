"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListWaitingWorkflowStepsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.pagination_token
    import capo_imagebuilder.types.workflow_step_execution_list


class ListWaitingWorkflowStepsResponse(TypedDict, closed=True):
    steps: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_list.WorkflowStepExecutionList"
    ]
    """<p>An array of the workflow steps that are waiting for action in your Amazon Web Services account. Each step is paused at a <code>WaitForAction</code> step, and remains in the list until you respond with <a>SendWorkflowStepAction</a> or the wait times out.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWaitingWorkflowStepsResponse:
    out: ListWaitingWorkflowStepsResponse = {}  # type: ignore[typeddict-item]
    if data.get("steps") is not None:
        import capo_imagebuilder.types.workflow_step_execution_list

        out["steps"] = (
            capo_imagebuilder.types.workflow_step_execution_list._deserialize_json(
                data["steps"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
