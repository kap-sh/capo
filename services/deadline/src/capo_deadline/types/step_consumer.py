"""Generated from Smithy shape ``com.amazonaws.deadline#StepConsumer``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.dependency_consumer_resolution_status
    import capo_deadline.types.step_id


class StepConsumer(TypedDict, closed=True):
    step_id: "capo_deadline.types.step_id.StepId"
    """The step ID."""
    status: "capo_deadline.types.dependency_consumer_resolution_status.DependencyConsumerResolutionStatus"
    """The step consumer status."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StepConsumer:
    out: StepConsumer = {}  # type: ignore[typeddict-item]
    if data.get("stepId") is not None:
        out["step_id"] = data["stepId"]
    else:
        out["step_id"] = ""
    if data.get("status") is not None:
        import capo_deadline.types.dependency_consumer_resolution_status

        out["status"] = (
            capo_deadline.types.dependency_consumer_resolution_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_deadline.types.dependency_consumer_resolution_status.DependencyConsumerResolutionStatus",
            "",
        )
    return out
