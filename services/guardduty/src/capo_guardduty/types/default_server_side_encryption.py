"""Generated from Smithy shape ``com.amazonaws.guardduty#DefaultServerSideEncryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class DefaultServerSideEncryption(TypedDict, closed=True):
    encryption_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>The type of encryption used for objects within the S3 bucket.</p>"""
    kms_master_key_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the KMS encryption key. Only available if the bucket <code>EncryptionType</code> is <code>aws:kms</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DefaultServerSideEncryption:
    out: DefaultServerSideEncryption = {}  # type: ignore[typeddict-item]
    if data.get("encryptionType") is not None:
        out["encryption_type"] = data["encryptionType"]
    if data.get("kmsMasterKeyArn") is not None:
        out["kms_master_key_arn"] = data["kmsMasterKeyArn"]
    return out
