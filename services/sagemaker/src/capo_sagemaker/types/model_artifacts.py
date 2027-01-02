"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelArtifacts``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.s3_uri


class ModelArtifacts(TypedDict, closed=True):
    s3_model_artifacts: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The path of the S3 object that contains the model artifacts. For example, <code>s3://bucket-name/keynameprefix/model.tar.gz</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelArtifacts:
    out: ModelArtifacts = {}  # type: ignore[typeddict-item]
    if data.get("S3ModelArtifacts") is not None:
        out["s3_model_artifacts"] = data["S3ModelArtifacts"]
    return out
