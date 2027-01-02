"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecycleExecutionState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution_status
    import capo_imagebuilder.types.non_empty_string


class LifecycleExecutionState(TypedDict, closed=True):
    status: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_status.LifecycleExecutionStatus"
    ]
    """<p>The runtime status of the lifecycle execution.</p>"""
    reason: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The reason for the current status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifecycleExecutionState:
    out: LifecycleExecutionState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_imagebuilder.types.lifecycle_execution_status

        out["status"] = (
            capo_imagebuilder.types.lifecycle_execution_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
