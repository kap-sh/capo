"""Generated from Smithy shape ``com.amazonaws.sagemaker#TensorBoardOutputConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.directory_path
    import capo_sagemaker.types.s3_uri


class TensorBoardOutputConfig(TypedDict, closed=True):
    local_path: NotRequired["capo_sagemaker.types.directory_path.DirectoryPath"]
    """<p>Path to local storage location for tensorBoard output. Defaults to <code>/opt/ml/output/tensorboard</code>.</p>"""
    s3_output_path: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>Path to Amazon S3 storage location for TensorBoard output.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TensorBoardOutputConfig) -> dict:
    out: dict = {}
    if "local_path" in value:
        out["LocalPath"] = value["local_path"]
    if "s3_output_path" in value:
        out["S3OutputPath"] = value["s3_output_path"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> TensorBoardOutputConfig:
    out: TensorBoardOutputConfig = {}  # type: ignore[typeddict-item]
    if data.get("LocalPath") is not None:
        out["local_path"] = data["LocalPath"]
    if data.get("S3OutputPath") is not None:
        out["s3_output_path"] = data["S3OutputPath"]
    return out
