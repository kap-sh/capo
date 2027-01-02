"""Generated from Smithy shape ``com.amazonaws.glue#S3EncryptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.s3_encryption

S3EncryptionList: TypeAlias = list["capo_glue.types.s3_encryption.S3Encryption"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3EncryptionList) -> list:
    import capo_glue.types.s3_encryption

    out: list = []
    for item in value:
        out.append(capo_glue.types.s3_encryption._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> S3EncryptionList:
    import capo_glue.types.s3_encryption

    out: S3EncryptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.s3_encryption._deserialize_aws_json_1_1(item))
    return out
