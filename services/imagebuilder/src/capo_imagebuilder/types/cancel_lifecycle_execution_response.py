"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CancelLifecycleExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution_id


class CancelLifecycleExecutionResponse(TypedDict, closed=True):
    lifecycle_execution_id: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_id.LifecycleExecutionId"
    ]
    """<p>The unique identifier of the lifecycle execution that the cancellation request applies to. The cancellation completes asynchronously.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelLifecycleExecutionResponse:
    out: CancelLifecycleExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecycleExecutionId") is not None:
        out["lifecycle_execution_id"] = data["lifecycleExecutionId"]
    return out
