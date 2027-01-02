"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string2048


class InferenceComponentMetadata(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.string2048.String2048"]
    """<p> The Amazon Resource Name (ARN) of the inference component. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceComponentMetadata:
    out: InferenceComponentMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
