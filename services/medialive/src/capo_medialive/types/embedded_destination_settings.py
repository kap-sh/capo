"""Generated from Smithy shape ``com.amazonaws.medialive#EmbeddedDestinationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min1_max63
    import capo_medialive.types.embedded_caption_position_settings
    import capo_medialive.types.embedded_destination_style_control
    import capo_medialive.types.embedded_mode_type


class EmbeddedDestinationSettings(TypedDict, closed=True):
    position: NotRequired[
        "capo_medialive.types.embedded_caption_position_settings.EmbeddedCaptionPositionSettings"
    ]
    """Specifies the position of the output captions. Applies only when styleControl is set to manual."""
    style_control: NotRequired[
        "capo_medialive.types.embedded_destination_style_control.EmbeddedDestinationStyleControl"
    ]
    """Controls the source of position and style information for the output captions. - "passthrough": Carry the caption position and style from the source captions. When the source captions are embedded, SCTE-20, or ancillary, the position and style are preserved exactly. When the source captions are another format, the position and any supported style are carried over. - "manual": Applies the specified styling and positioning. All other styling and positioning is given default values."""
    caption_service_channel: NotRequired[
        "capo_medialive.types.__integer_min1_max63.__integerMin1Max63"
    ]
    """CC Channel / Service number for 608/708 encode mode. Serves as both the 608 CC channel and the 708 service number (e.g., 1 = CC1 + Service 1). Only takes effect when the source is non-embedded (teletext, smart captions, etc.) — ignored in passthrough mode. Range 1-4: valid for embedded608Only, embedded708Only, or embedded608And708. Range 5-63: valid for embedded708Only."""
    embedded_mode: NotRequired[
        "capo_medialive.types.embedded_mode_type.EmbeddedModeType"
    ]
    """Controls what the encoder generates when in encode mode (non-embedded source → embedded destination). Ignored in passthrough mode (embedded source → embedded destination). - "embedded608Only": Generate CEA-608 CC pairs only (channel must be 1-4) - "embedded708Only": Generate CEA-708 service blocks only (channel 1-63) - "embedded608And708": Generate both 608 CC pairs and 708 service blocks (channel 1-4 gets both, 5-63 gets 708 only)"""


# --- restJson1 ser/de ---
def _serialize_json(value: EmbeddedDestinationSettings) -> dict:
    out: dict = {}
    if "position" in value:
        import capo_medialive.types.embedded_caption_position_settings

        out["position"] = (
            capo_medialive.types.embedded_caption_position_settings._serialize_json(
                value["position"]
            )
        )
    if "style_control" in value:
        import capo_medialive.types.embedded_destination_style_control

        out["styleControl"] = (
            capo_medialive.types.embedded_destination_style_control._serialize_json(
                value["style_control"]
            )
        )
    if "caption_service_channel" in value:
        out["captionServiceChannel"] = value["caption_service_channel"]
    if "embedded_mode" in value:
        import capo_medialive.types.embedded_mode_type

        out["embeddedMode"] = capo_medialive.types.embedded_mode_type._serialize_json(
            value["embedded_mode"]
        )
    return out


def _deserialize_json(data: dict) -> EmbeddedDestinationSettings:
    out: EmbeddedDestinationSettings = {}  # type: ignore[typeddict-item]
    if data.get("position") is not None:
        import capo_medialive.types.embedded_caption_position_settings

        out["position"] = (
            capo_medialive.types.embedded_caption_position_settings._deserialize_json(
                data["position"]
            )
        )
    if data.get("styleControl") is not None:
        import capo_medialive.types.embedded_destination_style_control

        out["style_control"] = (
            capo_medialive.types.embedded_destination_style_control._deserialize_json(
                data["styleControl"]
            )
        )
    if data.get("captionServiceChannel") is not None:
        out["caption_service_channel"] = data["captionServiceChannel"]
    if data.get("embeddedMode") is not None:
        import capo_medialive.types.embedded_mode_type

        out["embedded_mode"] = (
            capo_medialive.types.embedded_mode_type._deserialize_json(
                data["embeddedMode"]
            )
        )
    return out
