"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#CmafEncryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string
    import capo_mediapackage_vod.types.speke_key_provider


class CmafEncryption(TypedDict, closed=True):
    constant_initialization_vector: NotRequired[
        "capo_mediapackage_vod.types.__string.__string"
    ]
    """An optional 128-bit, 16-byte hex value represented by a 32-character string, used in conjunction with the key for encrypting blocks. If you don't specify a value, then MediaPackage creates the constant initialization vector (IV)."""
    speke_key_provider: NotRequired[
        "capo_mediapackage_vod.types.speke_key_provider.SpekeKeyProvider"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CmafEncryption) -> dict:
    out: dict = {}
    if "constant_initialization_vector" in value:
        out["constantInitializationVector"] = value["constant_initialization_vector"]
    if "speke_key_provider" in value:
        import capo_mediapackage_vod.types.speke_key_provider

        out["spekeKeyProvider"] = (
            capo_mediapackage_vod.types.speke_key_provider._serialize_json(
                value["speke_key_provider"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CmafEncryption:
    out: CmafEncryption = {}  # type: ignore[typeddict-item]
    if data.get("constantInitializationVector") is not None:
        out["constant_initialization_vector"] = data["constantInitializationVector"]
    if data.get("spekeKeyProvider") is not None:
        import capo_mediapackage_vod.types.speke_key_provider

        out["speke_key_provider"] = (
            capo_mediapackage_vod.types.speke_key_provider._deserialize_json(
                data["spekeKeyProvider"]
            )
        )
    return out
