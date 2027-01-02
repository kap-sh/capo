"""Generated from Smithy shape ``com.amazonaws.odb#AwsEncryptionKeyConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.external_id_type
    import capo_odb.types.kms_key_id_or_arn
    import capo_odb.types.role_arn


class AwsEncryptionKeyConfiguration(TypedDict, closed=True):
    iam_role_arn: NotRequired["capo_odb.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role that grants access to the KMS key.</p>"""
    external_id_type: NotRequired["capo_odb.types.external_id_type.ExternalIdType"]
    """<p>The type of external identifier associated with the encryption key.</p>"""
    kms_key_id: NotRequired["capo_odb.types.kms_key_id_or_arn.KmsKeyIdOrArn"]
    """<p>The identifier or ARN of the Amazon Web Services KMS key used for encryption.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AwsEncryptionKeyConfiguration:
    out: AwsEncryptionKeyConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("iamRoleArn") is not None:
        out["iam_role_arn"] = data["iamRoleArn"]
    if data.get("externalIdType") is not None:
        import capo_odb.types.external_id_type

        out["external_id_type"] = (
            capo_odb.types.external_id_type._deserialize_aws_json_1_0(
                data["externalIdType"]
            )
        )
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    return out
