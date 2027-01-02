"""Generated from Smithy shape ``com.amazonaws.sagemaker#BedrockModelImportMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string1024


class BedrockModelImportMetadata(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.string1024.String1024"]
    """<p> The Amazon Resource Name (ARN) of the Amazon Bedrock model import. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BedrockModelImportMetadata:
    out: BedrockModelImportMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
