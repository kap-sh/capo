"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetLifecycleExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution


class GetLifecycleExecutionResponse(TypedDict, closed=True):
    lifecycle_execution: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution.LifecycleExecution"
    ]
    """<p>Runtime details for the specified runtime instance of the lifecycle policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLifecycleExecutionResponse:
    out: GetLifecycleExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecycleExecution") is not None:
        import capo_imagebuilder.types.lifecycle_execution

        out["lifecycle_execution"] = (
            capo_imagebuilder.types.lifecycle_execution._deserialize_json(
                data["lifecycleExecution"]
            )
        )
    return out
