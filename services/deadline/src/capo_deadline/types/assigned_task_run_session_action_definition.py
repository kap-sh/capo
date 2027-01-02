"""Generated from Smithy shape ``com.amazonaws.deadline#AssignedTaskRunSessionActionDefinition``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.step_id
    import capo_deadline.types.task_id
    import capo_deadline.types.task_parameters


class AssignedTaskRunSessionActionDefinition(TypedDict, closed=True):
    task_id: NotRequired["capo_deadline.types.task_id.TaskId"]
    """The task ID."""
    step_id: "capo_deadline.types.step_id.StepId"
    """The step ID."""
    parameters: "capo_deadline.types.task_parameters.TaskParameters"
    """The parameters to include."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssignedTaskRunSessionActionDefinition:
    out: AssignedTaskRunSessionActionDefinition = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("stepId") is not None:
        out["step_id"] = data["stepId"]
    else:
        out["step_id"] = ""
    if data.get("parameters") is not None:
        import capo_deadline.types.task_parameters

        out["parameters"] = capo_deadline.types.task_parameters._deserialize_json(
            data["parameters"]
        )
    else:
        out["parameters"] = {}
    return out


def _redact_sensitive(value: AssignedTaskRunSessionActionDefinition) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "parameters" in value:
        out["parameters"] = "*** Sensitive Data Redacted ***"
    return out
