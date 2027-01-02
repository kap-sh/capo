"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DashIsoEncryptionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.dash_iso_playback_device_compatibility
    import capo_mediaconvert.types.speke_key_provider


class DashIsoEncryptionSettings(TypedDict, closed=True):
    playback_device_compatibility: NotRequired[
        "capo_mediaconvert.types.dash_iso_playback_device_compatibility.DashIsoPlaybackDeviceCompatibility"
    ]
    """This setting can improve the compatibility of your output with video players on obsolete devices. It applies only to DASH outputs with DRM encryption. Choose Unencrypted SEI only to correct problems with playback on older H.264 devices. Choose CENC v1 unencrypted headers to leave NAL unit headers and slice headers unencrypted for H.265 outputs, improving compatibility with strict HEVC decoders. Otherwise, keep the default setting CENC v1."""
    speke_key_provider: NotRequired[
        "capo_mediaconvert.types.speke_key_provider.SpekeKeyProvider"
    ]
    """If your output group type is HLS, DASH, or Microsoft Smooth, use these settings when doing DRM encryption with a SPEKE-compliant key provider. If your output group type is CMAF, use the SpekeKeyProviderCmaf settings instead."""


# --- restJson1 ser/de ---
def _serialize_json(value: DashIsoEncryptionSettings) -> dict:
    out: dict = {}
    if "playback_device_compatibility" in value:
        import capo_mediaconvert.types.dash_iso_playback_device_compatibility

        out["playbackDeviceCompatibility"] = (
            capo_mediaconvert.types.dash_iso_playback_device_compatibility._serialize_json(
                value["playback_device_compatibility"]
            )
        )
    if "speke_key_provider" in value:
        import capo_mediaconvert.types.speke_key_provider

        out["spekeKeyProvider"] = (
            capo_mediaconvert.types.speke_key_provider._serialize_json(
                value["speke_key_provider"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DashIsoEncryptionSettings:
    out: DashIsoEncryptionSettings = {}  # type: ignore[typeddict-item]
    if data.get("playbackDeviceCompatibility") is not None:
        import capo_mediaconvert.types.dash_iso_playback_device_compatibility

        out["playback_device_compatibility"] = (
            capo_mediaconvert.types.dash_iso_playback_device_compatibility._deserialize_json(
                data["playbackDeviceCompatibility"]
            )
        )
    if data.get("spekeKeyProvider") is not None:
        import capo_mediaconvert.types.speke_key_provider

        out["speke_key_provider"] = (
            capo_mediaconvert.types.speke_key_provider._deserialize_json(
                data["spekeKeyProvider"]
            )
        )
    return out
