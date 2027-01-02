"""Generated from Smithy shape ``com.amazonaws.datazone#StorageConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.kms_key_arn
    import capo_datazone.types.s3_path


class StorageConfig(TypedDict, closed=True):
    project_s3_path: NotRequired["capo_datazone.types.s3_path.S3Path"]
    """<p>The Amazon Simple Storage Service path for the project storage.</p>"""
    kms_key_arn: NotRequired["capo_datazone.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the KMS key used for encryption.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StorageConfig:
    out: StorageConfig = {}  # type: ignore[typeddict-item]
    if data.get("projectS3Path") is not None:
        out["project_s3_path"] = data["projectS3Path"]
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    return out
