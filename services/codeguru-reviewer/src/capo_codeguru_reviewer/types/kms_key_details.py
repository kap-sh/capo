"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#KMSKeyDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.encryption_option
    import capo_codeguru_reviewer.types.kms_key_id


class KMSKeyDetails(TypedDict, closed=True):
    kms_key_id: NotRequired["capo_codeguru_reviewer.types.kms_key_id.KMSKeyId"]
    """<p>The ID of the Amazon Web Services KMS key that is associated with a repository association.</p>"""
    encryption_option: NotRequired[
        "capo_codeguru_reviewer.types.encryption_option.EncryptionOption"
    ]
    """<p>The encryption option for a repository association. It is either owned by Amazon Web Services Key Management Service (KMS) (<code>AWS_OWNED_CMK</code>) or customer managed (<code>CUSTOMER_MANAGED_CMK</code>).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KMSKeyDetails) -> dict:
    out: dict = {}
    if "kms_key_id" in value:
        out["KMSKeyId"] = value["kms_key_id"]
    if "encryption_option" in value:
        import capo_codeguru_reviewer.types.encryption_option

        out["EncryptionOption"] = (
            capo_codeguru_reviewer.types.encryption_option._serialize_json(
                value["encryption_option"]
            )
        )
    return out


def _deserialize_json(data: dict) -> KMSKeyDetails:
    out: KMSKeyDetails = {}  # type: ignore[typeddict-item]
    if data.get("KMSKeyId") is not None:
        out["kms_key_id"] = data["KMSKeyId"]
    if data.get("EncryptionOption") is not None:
        import capo_codeguru_reviewer.types.encryption_option

        out["encryption_option"] = (
            capo_codeguru_reviewer.types.encryption_option._deserialize_json(
                data["EncryptionOption"]
            )
        )
    return out
