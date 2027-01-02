"""Generated from Smithy shape ``com.amazonaws.sagemaker#SharingSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.kms_key_id
    import capo_sagemaker.types.notebook_output_option
    import capo_sagemaker.types.s3_uri


class SharingSettings(TypedDict, closed=True):
    notebook_output_option: NotRequired[
        "capo_sagemaker.types.notebook_output_option.NotebookOutputOption"
    ]
    """<p>Whether to include the notebook cell output when sharing the notebook. The default is <code>Disabled</code>.</p>"""
    s3_output_path: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>When <code>NotebookOutputOption</code> is <code>Allowed</code>, the Amazon S3 bucket used to store the shared notebook snapshots.</p>"""
    s3_kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>When <code>NotebookOutputOption</code> is <code>Allowed</code>, the Amazon Web Services Key Management Service (KMS) encryption key ID used to encrypt the notebook cell output in the Amazon S3 bucket.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SharingSettings) -> dict:
    out: dict = {}
    if "notebook_output_option" in value:
        import capo_sagemaker.types.notebook_output_option

        out["NotebookOutputOption"] = (
            capo_sagemaker.types.notebook_output_option._serialize_aws_json_1_1(
                value["notebook_output_option"]
            )
        )
    if "s3_output_path" in value:
        out["S3OutputPath"] = value["s3_output_path"]
    if "s3_kms_key_id" in value:
        out["S3KmsKeyId"] = value["s3_kms_key_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SharingSettings:
    out: SharingSettings = {}  # type: ignore[typeddict-item]
    if data.get("NotebookOutputOption") is not None:
        import capo_sagemaker.types.notebook_output_option

        out["notebook_output_option"] = (
            capo_sagemaker.types.notebook_output_option._deserialize_aws_json_1_1(
                data["NotebookOutputOption"]
            )
        )
    if data.get("S3OutputPath") is not None:
        out["s3_output_path"] = data["S3OutputPath"]
    if data.get("S3KmsKeyId") is not None:
        out["s3_kms_key_id"] = data["S3KmsKeyId"]
    return out
