"""Generated from Smithy shape ``com.amazonaws.mediaconvert#MsSmoothEncryptionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.speke_key_provider


class MsSmoothEncryptionSettings(TypedDict, closed=True):
    speke_key_provider: NotRequired[
        "capo_mediaconvert.types.speke_key_provider.SpekeKeyProvider"
    ]
    """If your output group type is HLS, DASH, or Microsoft Smooth, use these settings when doing DRM encryption with a SPEKE-compliant key provider. If your output group type is CMAF, use the SpekeKeyProviderCmaf settings instead."""


# --- restJson1 ser/de ---
def _serialize_json(value: MsSmoothEncryptionSettings) -> dict:
    out: dict = {}
    if "speke_key_provider" in value:
        import capo_mediaconvert.types.speke_key_provider

        out["spekeKeyProvider"] = (
            capo_mediaconvert.types.speke_key_provider._serialize_json(
                value["speke_key_provider"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MsSmoothEncryptionSettings:
    out: MsSmoothEncryptionSettings = {}  # type: ignore[typeddict-item]
    if data.get("spekeKeyProvider") is not None:
        import capo_mediaconvert.types.speke_key_provider

        out["speke_key_provider"] = (
            capo_mediaconvert.types.speke_key_provider._deserialize_json(
                data["spekeKeyProvider"]
            )
        )
    return out
