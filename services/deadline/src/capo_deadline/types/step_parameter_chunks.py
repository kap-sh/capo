"""Generated from Smithy shape ``com.amazonaws.deadline#StepParameterChunks``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.default_task_count
    import capo_deadline.types.range_constraint
    import capo_deadline.types.target_runtime_seconds


class StepParameterChunks(TypedDict, closed=True):
    default_task_count: "capo_deadline.types.default_task_count.DefaultTaskCount"
    """The number of tasks to combine into a single chunk by default."""
    target_runtime_seconds: NotRequired[
        "capo_deadline.types.target_runtime_seconds.TargetRuntimeSeconds"
    ]
    """The number of seconds to aim for when forming chunks."""
    range_constraint: "capo_deadline.types.range_constraint.RangeConstraint"
    """Specifies whether the chunked ranges must be contiguous or can have gaps between them."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StepParameterChunks:
    out: StepParameterChunks = {}  # type: ignore[typeddict-item]
    if data.get("defaultTaskCount") is not None:
        out["default_task_count"] = data["defaultTaskCount"]
    else:
        out["default_task_count"] = 0
    if data.get("targetRuntimeSeconds") is not None:
        out["target_runtime_seconds"] = data["targetRuntimeSeconds"]
    if data.get("rangeConstraint") is not None:
        import capo_deadline.types.range_constraint

        out["range_constraint"] = (
            capo_deadline.types.range_constraint._deserialize_json(
                data["rangeConstraint"]
            )
        )
    else:
        import typing

        out["range_constraint"] = typing.cast(
            "capo_deadline.types.range_constraint.RangeConstraint", ""
        )
    return out
