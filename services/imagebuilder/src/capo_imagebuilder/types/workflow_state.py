"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.workflow_status


class WorkflowState(TypedDict, closed=True):
    status: NotRequired["capo_imagebuilder.types.workflow_status.WorkflowStatus"]
    """<p>The current state of the workflow.</p>"""
    reason: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Describes how or why the workflow changed state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowState:
    out: WorkflowState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_imagebuilder.types.workflow_status

        out["status"] = capo_imagebuilder.types.workflow_status._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
