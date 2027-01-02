"""Generated from Smithy shape ``com.amazonaws.glue#JobBookmarksEncryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.job_bookmarks_encryption_mode
    import capo_glue.types.kms_key_arn


class JobBookmarksEncryption(TypedDict, closed=True):
    job_bookmarks_encryption_mode: NotRequired[
        "capo_glue.types.job_bookmarks_encryption_mode.JobBookmarksEncryptionMode"
    ]
    """<p>The encryption mode to use for job bookmarks data.</p>"""
    kms_key_arn: NotRequired["capo_glue.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Resource Name (ARN) of the KMS key to be used to encrypt the data.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JobBookmarksEncryption) -> dict:
    out: dict = {}
    if "job_bookmarks_encryption_mode" in value:
        import capo_glue.types.job_bookmarks_encryption_mode

        out["JobBookmarksEncryptionMode"] = (
            capo_glue.types.job_bookmarks_encryption_mode._serialize_aws_json_1_1(
                value["job_bookmarks_encryption_mode"]
            )
        )
    if "kms_key_arn" in value:
        out["KmsKeyArn"] = value["kms_key_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> JobBookmarksEncryption:
    out: JobBookmarksEncryption = {}  # type: ignore[typeddict-item]
    if data.get("JobBookmarksEncryptionMode") is not None:
        import capo_glue.types.job_bookmarks_encryption_mode

        out["job_bookmarks_encryption_mode"] = (
            capo_glue.types.job_bookmarks_encryption_mode._deserialize_aws_json_1_1(
                data["JobBookmarksEncryptionMode"]
            )
        )
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    return out
