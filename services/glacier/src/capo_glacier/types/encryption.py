"""Generated from Smithy shape ``com.amazonaws.glacier#Encryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.encryption_type
    import capo_glacier.types.string


class Encryption(TypedDict, closed=True):
    encryption_type: NotRequired["capo_glacier.types.encryption_type.EncryptionType"]
    """<p>The server-side encryption algorithm used when storing job results in Amazon S3, for example <code>AES256</code> or <code>aws:kms</code>.</p>"""
    kms_key_id: NotRequired["capo_glacier.types.string.string"]
    """<p>The AWS KMS key ID to use for object encryption. All GET and PUT requests for an object protected by AWS KMS fail if not made by using Secure Sockets Layer (SSL) or Signature Version 4. </p>"""
    kms_context: NotRequired["capo_glacier.types.string.string"]
    """<p>Optional. If the encryption type is <code>aws:kms</code>, you can use this value to specify the encryption context for the job results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Encryption) -> dict:
    out: dict = {}
    if "encryption_type" in value:
        import capo_glacier.types.encryption_type

        out["EncryptionType"] = capo_glacier.types.encryption_type._serialize_json(
            value["encryption_type"]
        )
    if "kms_key_id" in value:
        out["KMSKeyId"] = value["kms_key_id"]
    if "kms_context" in value:
        out["KMSContext"] = value["kms_context"]
    return out


def _deserialize_json(data: dict) -> Encryption:
    out: Encryption = {}  # type: ignore[typeddict-item]
    if data.get("EncryptionType") is not None:
        import capo_glacier.types.encryption_type

        out["encryption_type"] = capo_glacier.types.encryption_type._deserialize_json(
            data["EncryptionType"]
        )
    if data.get("KMSKeyId") is not None:
        out["kms_key_id"] = data["KMSKeyId"]
    if data.get("KMSContext") is not None:
        out["kms_context"] = data["KMSContext"]
    return out
