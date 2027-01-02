"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIModelSourceS3``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.s3_uri


class AIModelSourceS3(TypedDict, closed=True):
    s3_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 URI of the model artifacts.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIModelSourceS3) -> dict:
    out: dict = {}
    if "s3_uri" in value:
        out["S3Uri"] = value["s3_uri"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIModelSourceS3:
    out: AIModelSourceS3 = {}  # type: ignore[typeddict-item]
    if data.get("S3Uri") is not None:
        out["s3_uri"] = data["S3Uri"]
    return out
