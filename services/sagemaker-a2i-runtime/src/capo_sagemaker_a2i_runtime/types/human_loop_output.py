"""Generated from Smithy shape ``com.amazonaws.sagemakera2iruntime#HumanLoopOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_a2i_runtime.types.string


class HumanLoopOutput(TypedDict, closed=True):
    output_s3_uri: NotRequired["capo_sagemaker_a2i_runtime.types.string.String"]
    """<p>The location of the Amazon S3 object where Amazon Augmented AI stores your human loop output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HumanLoopOutput:
    out: HumanLoopOutput = {}  # type: ignore[typeddict-item]
    if data.get("OutputS3Uri") is not None:
        out["output_s3_uri"] = data["OutputS3Uri"]
    return out
