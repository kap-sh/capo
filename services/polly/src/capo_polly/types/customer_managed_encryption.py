"""Generated from Smithy shape ``com.amazonaws.polly#CustomerManagedEncryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.encryption_context
    import capo_polly.types.kms_key_arn


class CustomerManagedEncryption(TypedDict, closed=True):
    kms_key_arn: "capo_polly.types.kms_key_arn.KmsKeyArn"
    """<p>The Amazon Resource Name (ARN) of the key. The key must be a symmetric encryption key in the same Amazon Web Services Region as the voice. To create the voice, you need <code>kms:DescribeKey</code>, <code>kms:GenerateDataKey</code>, and <code>kms:Decrypt</code> permissions on the key. To synthesize speech with the voice, you need <code>kms:Decrypt</code> permission on the key.</p>"""
    encryption_context: NotRequired[
        "capo_polly.types.encryption_context.EncryptionContext"
    ]
    """<p>The key-value pairs that Amazon Polly includes as the encryption context when it encrypts or decrypts the voice with the key. You can use these pairs in key policy conditions. Don't use keys that start with <code>aws:</code>, which are reserved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomerManagedEncryption) -> dict:
    out: dict = {}
    out["KmsKeyArn"] = value["kms_key_arn"]
    if "encryption_context" in value:
        import capo_polly.types.encryption_context

        out["EncryptionContext"] = capo_polly.types.encryption_context._serialize_json(
            value["encryption_context"]
        )
    return out


def _deserialize_json(data: dict) -> CustomerManagedEncryption:
    out: CustomerManagedEncryption = {}  # type: ignore[typeddict-item]
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    else:
        out["kms_key_arn"] = ""
    if data.get("EncryptionContext") is not None:
        import capo_polly.types.encryption_context

        out["encryption_context"] = (
            capo_polly.types.encryption_context._deserialize_json(
                data["EncryptionContext"]
            )
        )
    return out
