"""Generated from Smithy shape ``com.amazonaws.xray#EncryptionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.encryption_status
    import capo_xray.types.encryption_type
    import capo_xray.types.string


class EncryptionConfig(TypedDict, closed=True):
    key_id: NotRequired["capo_xray.types.string.String"]
    """<p>The ID of the KMS key used for encryption, if applicable.</p>"""
    status: NotRequired["capo_xray.types.encryption_status.EncryptionStatus"]
    """<p>The encryption status. While the status is <code>UPDATING</code>, X-Ray may encrypt data with a combination of the new and old settings.</p>"""
    type: NotRequired["capo_xray.types.encryption_type.EncryptionType"]
    """<p>The type of encryption. Set to <code>KMS</code> for encryption with KMS keys. Set to <code>NONE</code> for default encryption.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EncryptionConfig:
    out: EncryptionConfig = {}  # type: ignore[typeddict-item]
    if data.get("KeyId") is not None:
        out["key_id"] = data["KeyId"]
    if data.get("Status") is not None:
        import capo_xray.types.encryption_status

        out["status"] = capo_xray.types.encryption_status._deserialize_json(
            data["Status"]
        )
    if data.get("Type") is not None:
        import capo_xray.types.encryption_type

        out["type"] = capo_xray.types.encryption_type._deserialize_json(data["Type"])
    return out
