"""Generated from Smithy shape ``com.amazonaws.textract#EncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.encryption_kms_key_id
    import capo_textract.types.kms_encryption_context


class EncryptionConfiguration(TypedDict, closed=True):
    kms_key_id: "capo_textract.types.encryption_kms_key_id.EncryptionKmsKeyId"
    """<p>The identifier of the AWS KMS key to use for encryption. This can be a key ID, key ARN, alias name, or alias ARN.</p>"""
    kms_encryption_context: NotRequired[
        "capo_textract.types.kms_encryption_context.KmsEncryptionContext"
    ]
    """<p>A set of key-value pairs that Amazon Textract includes as the AWS KMS encryption context when encrypting and decrypting the resource.</p> <p>On <code>UpdateProject</code> and <code>UpdateBlueprint</code>, this member is the one exception to replacing a supplied configuration whole. If you omit it, the stored encryption context is kept. To clear a custom encryption context, specify an empty map (<code>{}</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EncryptionConfiguration) -> dict:
    out: dict = {}
    out["KmsKeyId"] = value["kms_key_id"]
    if "kms_encryption_context" in value:
        import capo_textract.types.kms_encryption_context

        out["KmsEncryptionContext"] = (
            capo_textract.types.kms_encryption_context._serialize_aws_json_1_1(
                value["kms_encryption_context"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> EncryptionConfiguration:
    out: EncryptionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    else:
        out["kms_key_id"] = ""
    if data.get("KmsEncryptionContext") is not None:
        import capo_textract.types.kms_encryption_context

        out["kms_encryption_context"] = (
            capo_textract.types.kms_encryption_context._deserialize_aws_json_1_1(
                data["KmsEncryptionContext"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EncryptionConfiguration) -> dict:
    out: dict = {}
    out["KmsKeyId"] = value["kms_key_id"]
    if "kms_encryption_context" in value:
        import capo_textract.types.kms_encryption_context

        out["KmsEncryptionContext"] = (
            capo_textract.types.kms_encryption_context._serialize_cbor(
                value["kms_encryption_context"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> EncryptionConfiguration:
    out: EncryptionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    else:
        out["kms_key_id"] = ""
    if data.get("KmsEncryptionContext") is not None:
        import capo_textract.types.kms_encryption_context

        out["kms_encryption_context"] = (
            capo_textract.types.kms_encryption_context._deserialize_cbor(
                data["KmsEncryptionContext"]
            )
        )
    return out
