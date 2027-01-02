"""Generated from Smithy shape ``com.amazonaws.codecommit#UpdateRepositoryEncryptionKeyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.kms_key_id
    import capo_codecommit.types.repository_id


class UpdateRepositoryEncryptionKeyOutput(TypedDict, closed=True):
    repository_id: NotRequired["capo_codecommit.types.repository_id.RepositoryId"]
    """<p>The ID of the repository.</p>"""
    kms_key_id: NotRequired["capo_codecommit.types.kms_key_id.KmsKeyId"]
    """<p>The ID of the encryption key.</p>"""
    original_kms_key_id: NotRequired["capo_codecommit.types.kms_key_id.KmsKeyId"]
    """<p>The ID of the encryption key formerly used to encrypt and decrypt the repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateRepositoryEncryptionKeyOutput:
    out: UpdateRepositoryEncryptionKeyOutput = {}  # type: ignore[typeddict-item]
    if data.get("repositoryId") is not None:
        out["repository_id"] = data["repositoryId"]
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    if data.get("originalKmsKeyId") is not None:
        out["original_kms_key_id"] = data["originalKmsKeyId"]
    return out
