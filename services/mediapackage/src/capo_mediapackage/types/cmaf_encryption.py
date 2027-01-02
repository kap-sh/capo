"""Generated from Smithy shape ``com.amazonaws.mediapackage#CmafEncryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__integer
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.cmaf_encryption_method
    import capo_mediapackage.types.speke_key_provider


class CmafEncryption(TypedDict, closed=True):
    constant_initialization_vector: NotRequired[
        "capo_mediapackage.types.__string.__string"
    ]
    """An optional 128-bit, 16-byte hex value represented by a 32-character string, used in conjunction with the key for encrypting blocks. If you don't specify a value, then MediaPackage creates the constant initialization vector (IV)."""
    encryption_method: NotRequired[
        "capo_mediapackage.types.cmaf_encryption_method.CmafEncryptionMethod"
    ]
    key_rotation_interval_seconds: NotRequired[
        "capo_mediapackage.types.__integer.__integer"
    ]
    """Time (in seconds) between each encryption key rotation."""
    speke_key_provider: NotRequired[
        "capo_mediapackage.types.speke_key_provider.SpekeKeyProvider"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CmafEncryption) -> dict:
    out: dict = {}
    if "constant_initialization_vector" in value:
        out["constantInitializationVector"] = value["constant_initialization_vector"]
    if "encryption_method" in value:
        import capo_mediapackage.types.cmaf_encryption_method

        out["encryptionMethod"] = (
            capo_mediapackage.types.cmaf_encryption_method._serialize_json(
                value["encryption_method"]
            )
        )
    if "key_rotation_interval_seconds" in value:
        out["keyRotationIntervalSeconds"] = value["key_rotation_interval_seconds"]
    if "speke_key_provider" in value:
        import capo_mediapackage.types.speke_key_provider

        out["spekeKeyProvider"] = (
            capo_mediapackage.types.speke_key_provider._serialize_json(
                value["speke_key_provider"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CmafEncryption:
    out: CmafEncryption = {}  # type: ignore[typeddict-item]
    if data.get("constantInitializationVector") is not None:
        out["constant_initialization_vector"] = data["constantInitializationVector"]
    if data.get("encryptionMethod") is not None:
        import capo_mediapackage.types.cmaf_encryption_method

        out["encryption_method"] = (
            capo_mediapackage.types.cmaf_encryption_method._deserialize_json(
                data["encryptionMethod"]
            )
        )
    if data.get("keyRotationIntervalSeconds") is not None:
        out["key_rotation_interval_seconds"] = data["keyRotationIntervalSeconds"]
    if data.get("spekeKeyProvider") is not None:
        import capo_mediapackage.types.speke_key_provider

        out["speke_key_provider"] = (
            capo_mediapackage.types.speke_key_provider._deserialize_json(
                data["spekeKeyProvider"]
            )
        )
    return out
