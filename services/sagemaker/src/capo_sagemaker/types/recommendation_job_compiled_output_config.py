"""Generated from Smithy shape ``com.amazonaws.sagemaker#RecommendationJobCompiledOutputConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.s3_uri


class RecommendationJobCompiledOutputConfig(TypedDict, closed=True):
    s3_output_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>Identifies the Amazon S3 bucket where you want SageMaker to store the compiled model artifacts.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecommendationJobCompiledOutputConfig) -> dict:
    out: dict = {}
    if "s3_output_uri" in value:
        out["S3OutputUri"] = value["s3_output_uri"]
    return out
