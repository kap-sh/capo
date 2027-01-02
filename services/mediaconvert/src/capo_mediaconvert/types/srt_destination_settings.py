"""Generated from Smithy shape ``com.amazonaws.mediaconvert#SrtDestinationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.srt_style_passthrough


class SrtDestinationSettings(TypedDict, closed=True):
    style_passthrough: NotRequired[
        "capo_mediaconvert.types.srt_style_passthrough.SrtStylePassthrough"
    ]
    """Set Style passthrough to ENABLED to use the available style, color, and position information from your input captions. MediaConvert uses default settings for any missing style and position information in your input captions. Set Style passthrough to DISABLED, or leave blank, to ignore the style and position information from your input captions and use simplified output captions."""


# --- restJson1 ser/de ---
def _serialize_json(value: SrtDestinationSettings) -> dict:
    out: dict = {}
    if "style_passthrough" in value:
        import capo_mediaconvert.types.srt_style_passthrough

        out["stylePassthrough"] = (
            capo_mediaconvert.types.srt_style_passthrough._serialize_json(
                value["style_passthrough"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SrtDestinationSettings:
    out: SrtDestinationSettings = {}  # type: ignore[typeddict-item]
    if data.get("stylePassthrough") is not None:
        import capo_mediaconvert.types.srt_style_passthrough

        out["style_passthrough"] = (
            capo_mediaconvert.types.srt_style_passthrough._deserialize_json(
                data["stylePassthrough"]
            )
        )
    return out
