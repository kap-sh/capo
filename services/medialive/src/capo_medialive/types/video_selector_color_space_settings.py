"""Generated from Smithy shape ``com.amazonaws.medialive#VideoSelectorColorSpaceSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.hdr10_settings


class VideoSelectorColorSpaceSettings(TypedDict, closed=True):
    hdr10_settings: NotRequired["capo_medialive.types.hdr10_settings.Hdr10Settings"]


# --- restJson1 ser/de ---
def _serialize_json(value: VideoSelectorColorSpaceSettings) -> dict:
    out: dict = {}
    if "hdr10_settings" in value:
        import capo_medialive.types.hdr10_settings

        out["hdr10Settings"] = capo_medialive.types.hdr10_settings._serialize_json(
            value["hdr10_settings"]
        )
    return out


def _deserialize_json(data: dict) -> VideoSelectorColorSpaceSettings:
    out: VideoSelectorColorSpaceSettings = {}  # type: ignore[typeddict-item]
    if data.get("hdr10Settings") is not None:
        import capo_medialive.types.hdr10_settings

        out["hdr10_settings"] = capo_medialive.types.hdr10_settings._deserialize_json(
            data["hdr10Settings"]
        )
    return out
