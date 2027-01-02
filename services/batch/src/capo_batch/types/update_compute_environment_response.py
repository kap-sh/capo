"""Generated from Smithy shape ``com.amazonaws.batch#UpdateComputeEnvironmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class UpdateComputeEnvironmentResponse(TypedDict, closed=True):
    compute_environment_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the compute environment. It can be up to 128 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (_).</p>"""
    compute_environment_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the compute environment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateComputeEnvironmentResponse:
    out: UpdateComputeEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("computeEnvironmentName") is not None:
        out["compute_environment_name"] = data["computeEnvironmentName"]
    if data.get("computeEnvironmentArn") is not None:
        out["compute_environment_arn"] = data["computeEnvironmentArn"]
    return out
