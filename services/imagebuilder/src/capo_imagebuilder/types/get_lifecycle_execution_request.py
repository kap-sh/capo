"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetLifecycleExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution_id


class GetLifecycleExecutionRequest(TypedDict, closed=True):
    lifecycle_execution_id: (
        "capo_imagebuilder.types.lifecycle_execution_id.LifecycleExecutionId"
    )
    """<p>The unique identifier for a runtime instance of the lifecycle policy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetLifecycleExecutionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetLifecycleExecutionRequest:
    out: GetLifecycleExecutionRequest = {}  # type: ignore[typeddict-item]
    if data.get("lifecycleExecutionId") is not None:
        out["lifecycle_execution_id"] = data["lifecycleExecutionId"]
    else:
        out["lifecycle_execution_id"] = ""
    return out
