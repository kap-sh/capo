"""Generated from Smithy shape ``com.amazonaws.sagemaker#FailStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string3072


class FailStepMetadata(TypedDict, closed=True):
    error_message: NotRequired["capo_sagemaker.types.string3072.String3072"]
    """<p>A message that you define and then is processed and rendered by the Fail step when the error occurs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FailStepMetadata:
    out: FailStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
