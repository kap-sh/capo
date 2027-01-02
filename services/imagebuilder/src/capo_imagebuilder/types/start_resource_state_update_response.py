"""Generated from Smithy shape ``com.amazonaws.imagebuilder#StartResourceStateUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.lifecycle_execution_id


class StartResourceStateUpdateResponse(TypedDict, closed=True):
    lifecycle_execution_id: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_id.LifecycleExecutionId"
    ]
    """<p>Identifies the lifecycle execution that performs the resource state update. Image Builder only returns this field when it started a lifecycle execution for the update. Use it with <a>GetLifecycleExecution</a> to track progress.</p>"""
    resource_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The requested Amazon Resource Name (ARN) of the Image Builder resource for the asynchronous update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartResourceStateUpdateResponse:
    out: StartResourceStateUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecycleExecutionId") is not None:
        out["lifecycle_execution_id"] = data["lifecycleExecutionId"]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    return out
