"""Generated from Smithy shape ``com.amazonaws.medialive#MultiplexVideoSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min100000_max100000000
    import capo_medialive.types.multiplex_statmux_video_settings


class MultiplexVideoSettings(TypedDict, closed=True):
    constant_bitrate: NotRequired[
        "capo_medialive.types.__integer_min100000_max100000000.__integerMin100000Max100000000"
    ]
    """The constant bitrate configuration for the video encode. When this field is defined, StatmuxSettings must be undefined."""
    statmux_settings: NotRequired[
        "capo_medialive.types.multiplex_statmux_video_settings.MultiplexStatmuxVideoSettings"
    ]
    """Statmux rate control settings. When this field is defined, ConstantBitrate must be undefined."""


# --- restJson1 ser/de ---
def _serialize_json(value: MultiplexVideoSettings) -> dict:
    out: dict = {}
    if "constant_bitrate" in value:
        out["constantBitrate"] = value["constant_bitrate"]
    if "statmux_settings" in value:
        import capo_medialive.types.multiplex_statmux_video_settings

        out["statmuxSettings"] = (
            capo_medialive.types.multiplex_statmux_video_settings._serialize_json(
                value["statmux_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MultiplexVideoSettings:
    out: MultiplexVideoSettings = {}  # type: ignore[typeddict-item]
    if data.get("constantBitrate") is not None:
        out["constant_bitrate"] = data["constantBitrate"]
    if data.get("statmuxSettings") is not None:
        import capo_medialive.types.multiplex_statmux_video_settings

        out["statmux_settings"] = (
            capo_medialive.types.multiplex_statmux_video_settings._deserialize_json(
                data["statmuxSettings"]
            )
        )
    return out
